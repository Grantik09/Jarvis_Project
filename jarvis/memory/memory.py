import sqlite3
import re
import os

# Ensure memory directory exists
memory_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(memory_dir, "database.db")

conn = sqlite3.connect(
    db_path,
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    key TEXT UNIQUE,
    value TEXT
)
""")

conn.commit()


def clean_text(text):

    text = text.lower()

    text = re.sub(
        r"[^a-zA-Z0-9 ]",
        "",
        text
    )

    return text.strip()


def save_memory(key, value):

    key = clean_text(key)
    value = value.strip()

    cursor.execute("""
    INSERT OR REPLACE INTO memories
    (key, value)
    VALUES (?, ?)
    """, (key, value))

    conn.commit()


def get_memory(key):

    key = clean_text(key)

    cursor.execute("""
    SELECT value FROM memories
    WHERE key=?
    """, (key,))

    result = cursor.fetchone()

    if result:
        return result[0]

    return None