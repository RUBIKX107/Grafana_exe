import sqlite3
from datetime import datetime

db_path = "../data/metrics.db"

def insert_metric(metric_name, value):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    timestamp = datetime.utcnow().isoformat() + "Z"

    cur.execute("""
        INSERT INTO metrics (timestamp, metric_name, value)
        VALUES (?, ?, ?)
    """, (timestamp, metric_name, value))

    conn.commit()
    conn.close()

    print(f"Inserted: {metric_name} = {value} at {timestamp}")

# Example usage:
# insert_metric("cpu_usage", 42.7)
