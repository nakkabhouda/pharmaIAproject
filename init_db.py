import sqlite3

conn = sqlite3.connect("pharmacy.db")
c = conn.cursor()

# =========================
# TABLE MEDICINES
# =========================
c.execute("""
CREATE TABLE IF NOT EXISTS medicines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    price REAL,
    stock INTEGER
)
""")

# =========================
# TABLE SALES
# =========================
c.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_id INTEGER,
    quantity INTEGER,
    sale_date TEXT
)
""")

# =========================
# TABLE USERS
# =========================
c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

# =========================
# 🔥 TABLE STOCK MOVEMENTS (MANQUANTE)
# =========================
c.execute("""
CREATE TABLE IF NOT EXISTS stock_movements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_id INTEGER,
    quantity INTEGER,
    type TEXT,
    date TEXT
)
""")

conn.commit()
conn.close()

print("✅ Database initialized successfully")