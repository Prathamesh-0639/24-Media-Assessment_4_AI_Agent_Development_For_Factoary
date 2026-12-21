import json
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "factorymind.db"

def _connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            machine_id TEXT NOT NULL,
            risk_level TEXT NOT NULL,
            risk_score INTEGER NOT NULL,
            approval_status TEXT NOT NULL,
            payload_json TEXT NOT NULL
        )
    """)
    return conn

def save_event(result: dict) -> None:
    with _connect() as conn:
        conn.execute(
            "INSERT INTO events (timestamp, machine_id, risk_level, risk_score, approval_status, payload_json) VALUES (?, ?, ?, ?, ?, ?)",
            (
                result["timestamp"],
                result["sensor"]["machine_id"],
                result["prediction"]["risk_level"],
                result["prediction"]["risk_score"],
                result["approval_status"],
                json.dumps(result),
            ),
        )

def get_events(limit: int = 100) -> list[dict]:
    with _connect() as conn:
        rows = conn.execute(
            "SELECT payload_json FROM events ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [json.loads(row[0]) for row in rows]
