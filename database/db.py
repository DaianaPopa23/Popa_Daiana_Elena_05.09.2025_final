import sqlite3
from pathlib import Path

DB_DIR = Path(__file__).resolve().parent
TOURS_DB = DB_DIR / "tours.db"
CONTENT_DB = DB_DIR / "content.db"

def get_conn(db_path):
    return sqlite3.connect(db_path)

def init_all():
    # tours
    conn = get_conn(TOURS_DB); cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS tours(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        region TEXT NOT NULL,
        difficulty TEXT NOT NULL,
        days INTEGER NOT NULL,
        price REAL NOT NULL,
        description TEXT
    )""")
    conn.commit(); conn.close()

    # content
    conn = get_conn(CONTENT_DB); cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS posts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        body TEXT NOT NULL
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS testimonials(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        author TEXT NOT NULL,
        rating INTEGER NOT NULL,
        content TEXT NOT NULL
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS team_members(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        role TEXT NOT NULL,
        experience_years INTEGER NOT NULL DEFAULT 0,
        bio TEXT
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS collaborations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        partner TEXT NOT NULL,
        project_name TEXT NOT NULL,
        summary TEXT,
        link TEXT
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS contact_messages(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        message TEXT NOT NULL
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS newsletter_subscribers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT NOT NULL UNIQUE
    )""")
    conn.commit(); conn.close()
