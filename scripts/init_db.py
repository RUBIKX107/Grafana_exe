import sqlite3
import os

# Ensure data folder exists
os.makedirs("../data", exist_ok=True)

db_path = "../data/metrics.db"

conn = sqlite3.connect(db_path)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    metric_name TEXT NOT NULL,
    value REAL NOT NULL
)
""")

conn.commit()
conn.close()

print("Database initialized at:", db_path)
