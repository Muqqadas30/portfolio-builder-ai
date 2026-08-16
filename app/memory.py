import sqlite3
import datetime
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "outputs", "memory.db")


def init_memory():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT,
            tools_used TEXT,
            saved_file TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_memory(description, tools_used, saved_file):
    print("[Tool Called]: Memory Tool (Save)")
    init_memory()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO memory (description, tools_used, saved_file, created_at) VALUES (?, ?, ?, ?)",
        (description, tools_used, saved_file, datetime.datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def get_recent_memory(limit=5):
    print("[Tool Called]: Memory Tool (Recall)")
    init_memory()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT description, tools_used, saved_file, created_at FROM memory ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()

    memory_list = []
    for row in rows:
        memory_list.append({
            "description": row[0],
            "tools_used": row[1],
            "saved_file": row[2],
            "created_at": row[3]
        })
    return memory_list