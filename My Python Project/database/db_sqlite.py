# ==============================
# database/db_sqlite.py
# ==============================

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "library.db")

def create_database():
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        # ---------- Books Table ----------
        cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            genre TEXT,
            year INTEGER
        )
        """)

        # ---------- Members Table ----------
        cur.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
        """)

        # ---------- Issued Books Table ----------
        cur.execute("""
        CREATE TABLE IF NOT EXISTS issued_books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER,
            member_id INTEGER,
            issue_date TEXT,
            return_date TEXT,
            FOREIGN KEY (book_id) REFERENCES books (id),
            FOREIGN KEY (member_id) REFERENCES members (id)
        )
        """)

        conn.commit()
        print("✅ SQLite database and tables created successfully.")
        conn.close()

    except Exception as e:
        print(f"❌ Error creating database: {e}")

if __name__ == "__main__":
    create_database()
