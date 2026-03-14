import sqlite3

conn = sqlite3.connect("data.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    value REAL
)
""")

# Insert sample data
cur.execute("INSERT INTO metrics (timestamp, value) VALUES ('2024-01-01T00:00:00Z', 10.5)")
cur.execute("INSERT INTO metrics (timestamp, value) VALUES ('2024-01-01T01:00:00Z', 12.3)")

conn.commit()
conn.close()
