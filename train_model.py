import sqlite3
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# =========================
# 1. LOAD DATA
# =========================
conn = sqlite3.connect("pharmacy.db")
df = pd.read_sql_query("""
    SELECT medicine_id, sale_date, quantity
    FROM sales
""", conn)
conn.close()

# =========================
# 2. CLEAN & AGGREGATE
# =========================
df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")
df = df.dropna()
df["sale_date"] = df["sale_date"].dt.normalize()

df = df.groupby(["medicine_id", "sale_date"])["quantity"].sum().reset_index()

# =========================
# 3. TIME-SERIES RECONSTITUTION
# =========================
df_list = []
for medicine_id in df["medicine_id"].unique():
    med_data = df[df["medicine_id"] == medicine_id].set_index("sale_date")
    if len(med_data) > 0:
        idx = pd.date_range(start=med_data.index.min(), end=med_data.index.max(), freq='D')
        med_data = med_data.reindex(idx, fill_value=0)
        med_data["medicine_id"] = medicine_id
        med_data = med_data.reset_index(names="sale_date")
        df_list.append(med_data)

if df_list:
    df = pd.concat(df_list, ignore_index=True)
else:
    df = pd.DataFrame(columns=["sale_date", "medicine_id", "quantity"])

df = df.sort_values(["medicine_id", "sale_date"])

# =========================
# 4. FEATURE ENGINEERING
# =========================
df["lag_1"] = df.groupby("medicine_id")["quantity"].shift(1)
df["lag_2"] = df.groupby("medicine_id")["quantity"].shift(2)
df["lag_3"] = df.groupby("medicine_id")["quantity"].shift(3)

df["rolling_3"] = df.groupby("medicine_id")["quantity"].transform(
    lambda x: x.rolling(3, min_periods=1).mean()
)
df["rolling_7"] = df.groupby("medicine_id")["quantity"].transform(
    lambda x: x.rolling(7, min_periods=1).mean()
)

df["date_num"] = df["sale_date"].map(pd.Timestamp.toordinal)
df["day_of_week"] = df["sale_date"].dt.dayofweek
df["month"] = df["sale_date"].dt.month

df = df.dropna()

# =========================
# 5. TRAINING
# =========================
models = {}
features = ["date_num", "day_of_week", "month", "lag_1", "lag_2", "lag_3", "rolling_3", "rolling_7"]

for medicine_id in df["medicine_id"].unique():
    data = df[df["medicine_id"] == medicine_id]

    if len(data) < 5:
        continue

    X = data[features]
    y = data["quantity"]

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)

    preds = model.predict(X)
    mae = mean_absolute_error(y, preds)
    print(f"ID {medicine_id} | Lignes: {len(data)} | MAE: {mae:.2f}")

    models[medicine_id] = model

# =========================
# 6. EXPORT
# =========================
joblib.dump(models, "model.pkl")
print("Export terminé : model.pkl mis à jour.")
