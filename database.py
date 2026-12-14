
import sqlite3
from datetime import datetime

DATABASE = "logs.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            source TEXT NOT NULL,
            level TEXT NOT NULL,
            message TEXT NOT NULL,
            error_detected INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


def insert_log(source, level, message):
    error_detected = 1 if level.upper() in ("ERROR", "CRITICAL") else 0

    conn = get_connection()

    conn.execute("""
        INSERT INTO logs
        (timestamp, source, level, message, error_detected)
        VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        source,
        level.upper(),
        message,
        error_detected
    ))

    conn.commit()
    conn.close()


def get_all_logs():
    conn = get_connection()
    logs = conn.execute(
        "SELECT * FROM logs ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return [dict(log) for log in logs]


def get_log_statistics():
    conn = get_connection()

    total = conn.execute(
        "SELECT COUNT(*) FROM logs"
    ).fetchone()[0]

    errors = conn.execute(
        "SELECT COUNT(*) FROM logs WHERE level IN ('ERROR', 'CRITICAL')"
    ).fetchone()[0]

    warnings = conn.execute(
        "SELECT COUNT(*) FROM logs WHERE level = 'WARNING'"
    ).fetchone()[0]

    conn.close()

    return {
        "total": total,
        "errors": errors,
        "warnings": warnings
    }
