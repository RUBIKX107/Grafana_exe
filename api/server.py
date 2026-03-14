from fastapi import FastAPI
import sqlite3

app = FastAPI()

DB_PATH = "../data/metrics.db"

@app.get("/metrics")
def get_metrics():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT timestamp, metric_name, value FROM metrics ORDER BY timestamp ASC")
    rows = cur.fetchall()

    conn.close()

    return [
        {"timestamp": r[0], "metric_name": r[1], "value": r[2]}
        for r in rows
    ]
