from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent.parent / "tasktact.db"

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with get_connection() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                category TEXT DEFAULT 'General',
                priority TEXT DEFAULT 'Medium',
                difficulty TEXT DEFAULT 'Medium',
                estimated_minutes INTEGER DEFAULT 30,
                deadline TEXT,
                energy TEXT DEFAULT 'Medium',
                status TEXT DEFAULT 'Pending',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                completed_at TEXT
            )
        """)
