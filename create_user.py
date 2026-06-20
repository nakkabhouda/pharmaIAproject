from werkzeug.security import generate_password_hash
import sqlite3

conn = sqlite3.connect("pharmacy.db")

username = "admin"
password = generate_password_hash("admin123")

conn.execute("""
INSERT INTO users (username, password)
VALUES (?, ?)
""", (username, password))

conn.commit()
conn.close()

print("User admin créé")