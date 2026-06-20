import sqlite3

conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

# =========================
# USERS
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# =========================
# MEDICINES
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS medicines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    price REAL,
    stock INTEGER
)
""")

# =========================
# SALES
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_id INTEGER,
    quantity INTEGER,
    sale_date TEXT,
    FOREIGN KEY(medicine_id) REFERENCES medicines(id)
)
""")

# =========================
# STOCK MOVEMENTS
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS stock_movements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_id INTEGER,
    quantity INTEGER,
    type TEXT,
    date TEXT
)
""")

# =========================
# ADMIN USER
# =========================
cursor.execute("""
INSERT OR IGNORE INTO users(username,password)
VALUES('admin','admin123')
""")
SELECT COUNT(*) FROM medicines;
conn.commit()
conn.close()


print("✅ Base de données créée avec succès")
