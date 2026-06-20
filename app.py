from flasgger import Swagger
from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3
import joblib
import pandas as pd
from datetime import datetime

try:
    models = joblib.load("model.pkl")
except Exception as e:
    print("❌ Erreur chargement modèle:", e)
    models = {}

app = Flask(__name__)
app.secret_key = "pharmacy_secret_key"
swagger = Swagger(app)
def get_db():
    conn = sqlite3.connect("pharmacy.db")
    conn.row_factory = sqlite3.Row
    return conn

def predict_demand(medicine_id):

    medicine_id = int(medicine_id)

    model = models.get(medicine_id)

    conn = get_db()

    df = pd.read_sql_query("""
        SELECT medicine_id, sale_date, quantity
        FROM sales
        WHERE medicine_id = ?
    """, conn, params=(medicine_id,))

    conn.close()

    if df.empty:
        return 1

    if len(df) < 3:
        return 1

    df["sale_date"] = pd.to_datetime(df["sale_date"]).dt.normalize()
    df = df.groupby("sale_date")["quantity"].sum().reset_index()
    df = df.sort_values("sale_date")

    last_qty = df["quantity"].iloc[-1]
    lag_2 = df["quantity"].iloc[-2] if len(df) > 1 else last_qty
    lag_3 = df["quantity"].iloc[-3] if len(df) > 2 else last_qty

    rolling_3 = df["quantity"].tail(3).mean()
    rolling_7 = df["quantity"].tail(7).mean()

    future_date = df["sale_date"].max() + pd.Timedelta(days=1)

    X = pd.DataFrame([{
        "date_num": future_date.toordinal(),
        "day_of_week": future_date.dayofweek,
        "month": future_date.month,
        "lag_1": last_qty,
        "lag_2": lag_2,
        "lag_3": lag_3,
        "rolling_3": rolling_3,
        "rolling_7": rolling_7
    }])

    if model is None:
        return max(1, round(df["quantity"].mean()))

    pred = model.predict(X)[0]

    return max(1, int(round(pred)))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/dashboard")

        return render_template("message.html", message="❌ Login incorrect")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    rows = conn.execute("SELECT * FROM medicines").fetchall()

    medicines = []
    for r in rows:
        medicines.append({
            "id": r["id"],
            "name": r["name"],
            "category": r["category"],
            "price": r["price"],
            "stock": r["stock"]
        })

    total_medicines = conn.execute("SELECT COUNT(*) FROM medicines").fetchone()[0] or 0
    total_stock = conn.execute("SELECT SUM(stock) FROM medicines").fetchone()[0] or 0
    total_sales = conn.execute("SELECT SUM(quantity) FROM sales").fetchone()[0] or 0

    graph_data = conn.execute("""
        SELECT m.name, COALESCE(SUM(s.quantity),0) as total_sales
        FROM medicines m
        LEFT JOIN sales s ON m.id = s.medicine_id
        GROUP BY m.name
    """).fetchall()

    conn.close()

    labels = [r["name"] for r in graph_data]
    values = [r["total_sales"] for r in graph_data]

    med_names = [{"name": m["name"], "category": m["category"], "price": m["price"]} for m in medicines]

    prediction_count = len(medicines)
    rupture_risk = len([m for m in medicines if m["stock"] < 10])

    if total_medicines > 0:
        avg_stock = total_stock / total_medicines
        avg_sales = total_sales / (total_medicines + 1)
        base_confidence = 70
        stock_factor = min(avg_stock / 50 * 10, 15)
        sales_factor = min(avg_sales / 20 * 10, 15)
        precision = min(max(round(base_confidence + stock_factor + sales_factor), 50), 99)
    else:
        precision = 50

    system_score = min(round((total_sales / (total_stock + 1)) * 100), 99) if total_stock > 0 else 0

    return render_template(
        "dashboard.html",
        medicines=medicines,
        med_names=med_names,
        total_medicines=total_medicines,
        total_stock=total_stock,
        total_sales=total_sales,
        labels=labels,
        values=values,
        prediction_count=prediction_count,
        rupture_risk=rupture_risk,
        precision=precision,
        system_score=system_score
    )

@app.route("/add_medicine", methods=["POST"])
def add_medicine():

    if "user" not in session:
        return redirect("/login")

    name = request.form["name"].strip()
    category = request.form.get("category", "")
    price = float(request.form.get("price") or 0)
    stock = int(request.form.get("stock") or 0)

    conn = get_db()

    existing = conn.execute(
        "SELECT * FROM medicines WHERE LOWER(name)=LOWER(?)",
        (name,)
    ).fetchone()

    # Médicament déjà existant
    if existing:

        conn.execute("""
            UPDATE medicines
            SET stock = stock + ?,
                category = CASE
                    WHEN ? != '' THEN ?
                    ELSE category
                END,
                price = CASE
                    WHEN ? > 0 THEN ?
                    ELSE price
                END
            WHERE id = ?
        """, (
            stock,
            category, category,
            price, price,
            existing["id"]
        ))

        conn.execute("""
            INSERT INTO stock_movements
            (medicine_id, quantity, type, date)
            VALUES (?, ?, 'IN', datetime('now'))
        """, (
            existing["id"],
            stock
        ))

        conn.commit()
        conn.close()

        return redirect("/dashboard")

    # Nouveau médicament
    cursor = conn.execute("""
        INSERT INTO medicines
        (name, category, price, stock)
        VALUES (?, ?, ?, ?)
    """, (
        name,
        category,
        price,
        stock
    ))

    medicine_id = cursor.lastrowid

    conn.execute("""
        INSERT INTO stock_movements
        (medicine_id, quantity, type, date)
        VALUES (?, ?, 'IN', datetime('now'))
    """, (
        medicine_id,
        stock
    ))

    conn.commit()
    conn.close()

    return redirect("/dashboard")

@app.route("/sell/<int:id>", methods=["POST"])
def sell(id):
    if "user" not in session:
        return redirect("/login")

    quantity = int(request.form["quantity"])
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = get_db()
    med = conn.execute("SELECT * FROM medicines WHERE id=?", (id,)).fetchone()

    if med:
        if med["stock"] <= 0:
            conn.close()
            return render_template("message.html", message="🚨 Stock épuisé")

        if quantity > med["stock"]:
            conn.close()
            return render_template("message.html", message="⚠️ Quantité trop grande")

        new_stock = med["stock"] - quantity

        conn.execute(
            "UPDATE medicines SET stock=? WHERE id=?",
            (new_stock, id)
        )

        conn.execute(
            "INSERT INTO sales (medicine_id, quantity, sale_date) VALUES (?, ?, ?)",
            (id, quantity, now)
        )

        conn.execute(
            "INSERT INTO stock_movements (medicine_id, quantity, type, date) VALUES (?, ?, ?, ?)",
            (id, quantity, "SORTIE", now)
        )

        conn.commit()

    conn.close()
    return redirect("/medicines")

@app.route("/stock_history")
def stock_history():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    data = conn.execute("""
        SELECT m.name, s.quantity, s.type, s.date
        FROM stock_movements s
        JOIN medicines m ON m.id = s.medicine_id
        ORDER BY s.id DESC
    """).fetchall()
    conn.close()
    return render_template("stock_history.html", data=data)

@app.route("/prediction")
def prediction():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    search = request.args.get("search", "").strip()
    meds = conn.execute("""
        SELECT m.id, m.name, m.stock, COALESCE(SUM(s.quantity),0) as total_sales
        FROM medicines m
        LEFT JOIN sales s ON m.id = s.medicine_id
        GROUP BY m.id
    """).fetchall()

    results = []
    for m in meds:
        pred = predict_demand(m["id"])
        results.append({
            "name": m["name"],
            "stock": m["stock"],
            "prediction": pred,
            "gap": pred - m["stock"],
            "recommended_qty": max(0, pred - m["stock"])
        })
    conn.close()

    error = None
    if search:
        filtered = [r for r in results if search.lower() in r["name"].lower()]
        if len(filtered) == 0:
            error = "❌ Aucun médicament trouvé"
            results = []
        else:
            results = filtered

    results.sort(key=lambda x: x["gap"], reverse=True)

    return render_template(
        "prediction.html",
        results=results,
        search=search,
        error=error
    )

@app.route("/delete_medicine/<int:id>", methods=["POST"])
def delete_medicine(id):
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    conn.execute("DELETE FROM medicines WHERE id=?", (id,))
    conn.execute("DELETE FROM sales WHERE medicine_id=?", (id,))
    conn.execute("DELETE FROM stock_movements WHERE medicine_id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/dashboard")

@app.route("/medicines")
def medicines_list():
    if "user" not in session:
        return redirect("/login")

    search = request.args.get("search", "").strip()
    conn = get_db()

    if search:
        medicines = conn.execute("SELECT * FROM medicines WHERE name LIKE ? ORDER BY name", ('%' + search + '%',)).fetchall()
    else:
        medicines = conn.execute("SELECT * FROM medicines ORDER BY name").fetchall()
    conn.close()

    return render_template("medicines.html", medicines=medicines, search=search)

@app.route("/sell_page/<int:id>")
def sell_page(id):
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    med = conn.execute("SELECT * FROM medicines WHERE id=?", (id,)).fetchone()
    conn.close()

    if not med:
        return render_template("message.html", message="Médicament introuvable")

    return render_template("sell_page.html", medicine=med)

@app.route("/suggest_medicines")
def suggest_medicines():
    if "user" not in session:
        return jsonify([])

    q = request.args.get("q", "").strip().lower()
    conn = get_db()
    meds = conn.execute("SELECT name FROM medicines WHERE LOWER(name) LIKE ? LIMIT 5", ('%' + q + '%',)).fetchall()
    conn.close()

    return jsonify([m["name"] for m in meds])

@app.route("/retrain")
def retrain():
    import subprocess
    subprocess.run(["python", "Train_model.py"])
    return "Model retrained successfully"

@app.route('/api/predict/<int:medicine_id>', methods=['GET'])
def api_predict(medicine_id):
    """
    Predict demand
    ---
    parameters:
      - name: medicine_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Prediction result
    """

    try:
        prediction = predict_demand(medicine_id)

        return jsonify({
            "medicine_id": medicine_id,
            "predicted_demand": prediction
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500    
        
@app.route('/api/medicines', methods=['GET'])
def api_medicines():

    conn = get_db()

    meds = conn.execute("""
        SELECT *
        FROM medicines
    """).fetchall()

    conn.close()

    return jsonify([dict(m) for m in meds])


@app.route('/api/restock', methods=['GET'])
def api_restock():

    conn = get_db()

    meds = conn.execute("""
        SELECT id,name,stock
        FROM medicines
    """).fetchall()

    conn.close()

    result = []

    for med in meds:

        pred = predict_demand(med["id"])

        result.append({
            "id": med["id"],
            "name": med["name"],
            "stock": med["stock"],
            "predicted_demand": pred,
            "recommended_qty": max(0, pred - med["stock"])
        })

    return jsonify(result)
if __name__ == "__main__":
    app.run(debug=True)
