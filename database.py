import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database" / "ids.db"


def initialize_database():
    DATABASE.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                source_ip TEXT,
                source_port INTEGER,
                destination_ip TEXT,
                destination_port INTEGER,
                protocol TEXT,
                signature TEXT,
                category TEXT,
                severity INTEGER,
                action TEXT
            )
            '''
        )
        connection.commit()


def save_alert(alert):
    initialize_database()

    with sqlite3.connect(DATABASE) as connection:
        connection.execute(
            '''
            INSERT INTO alerts (
                timestamp,
                source_ip,
                source_port,
                destination_ip,
                destination_port,
                protocol,
                signature,
                category,
                severity,
                action
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''',
            (
                alert.get("timestamp", ""),
                alert.get("source_ip", "Unknown"),
                alert.get("source_port", 0),
                alert.get("destination_ip", "Unknown"),
                alert.get("destination_port", 0),
                alert.get("protocol", "Unknown"),
                alert.get("signature", "Unknown"),
                alert.get("category", "Unknown"),
                alert.get("severity", 3),
                alert.get("action", "alert"),
            ),
        )
        connection.commit()


def get_alerts(limit=100):
    initialize_database()

    with sqlite3.connect(DATABASE) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            '''
            SELECT *
            FROM alerts
            ORDER BY id DESC
            LIMIT ?
            ''',
            (limit,),
        ).fetchall()

    return [dict(row) for row in rows]


def get_statistics():
    initialize_database()

    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.cursor()

        total = cursor.execute(
            "SELECT COUNT(*) FROM alerts"
        ).fetchone()[0]

        high = cursor.execute(
            "SELECT COUNT(*) FROM alerts WHERE severity = 1"
        ).fetchone()[0]

        medium = cursor.execute(
            "SELECT COUNT(*) FROM alerts WHERE severity = 2"
        ).fetchone()[0]

        low = cursor.execute(
            "SELECT COUNT(*) FROM alerts WHERE severity >= 3"
        ).fetchone()[0]

    return {
        "total": total,
        "high": high,
        "medium": medium,
        "low": low,
    }
