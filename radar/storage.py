"""SQLite storage and deduplication."""
import os
import sqlite3
from contextlib import contextmanager

DB_PATH = os.getenv("DATABASE_PATH", "voltrix_radar.db")

@contextmanager
def connection():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    try:
        db.execute("""CREATE TABLE IF NOT EXISTS items (
            item_id TEXT PRIMARY KEY, title TEXT NOT NULL, url TEXT NOT NULL,
            source TEXT NOT NULL, category TEXT NOT NULL, published TEXT,
            summary TEXT, confidence TEXT NOT NULL, discovered_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")
        db.commit()
        yield db
        db.commit()
    finally:
        db.close()

def add_item(item):
    with connection() as db:
        cur = db.execute(
            "INSERT OR IGNORE INTO items(item_id,title,url,source,category,published,summary,confidence) VALUES(?,?,?,?,?,?,?,?)",
            (item["item_id"], item["title"], item["url"], item["source"], item["category"],
             item.get("published",""), item.get("summary",""), item["confidence"])
        )
        return cur.rowcount == 1

def latest(limit=10):
    with connection() as db:
        rows = db.execute("SELECT * FROM items ORDER BY discovered_at DESC LIMIT ?", (limit,)).fetchall()
        return [dict(x) for x in rows]
