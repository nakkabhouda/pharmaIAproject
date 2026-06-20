import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("pharmacy.db")
cursor = conn.cursor()

for i in range(50):
    medicine_id = random.randint(1, 5)
    quantity = random.randint(1, 10)

    fake_date = datetime.now() - timedelta(days=random.randint(0, 30))

    cursor.execute("""
        INSERT INTO sales (medicine_id, quantity, sale_date)
        VALUES (?, ?, ?)
    """, (medicine_id, quantity, fake_date.strftime("%Y-%m-%d %H:%M:%S")))

conn.commit()
conn.close()

print("Données ajoutées ✅")