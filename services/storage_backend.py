# services/storage_backend.py
"""
Thin storage abstraction for CareerLaunch.

For v0.9, this can use either:
- SQLite (recommended), or
- CSV files

All CRUD helpers live here. Services call these helpers only.
"""

import logging
import sqlite3
from pathlib import Path

logger = logging.getLogger(__name__)

# Placeholder connection / file config
DB_PATH = Path("data/careerlaunch.db")
def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_storage():
    logger.info("Initializing SQLite storage...")

    conn = get_conn()
    cur = conn.cursor()

    # Job seekers table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS job_seekers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            location TEXT,
            years_experience INTEGER,
            skills TEXT,
            resume_text TEXT
        );
    """)

    # Recruiters table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS recruiters (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            company TEXT
        );
    """)

    # Jobs table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            recruiter_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            skills_required TEXT,
            location TEXT,
            salary_min INTEGER,
            salary_max INTEGER,
            job_type TEXT,
            posted_at TEXT,
            views_count INTEGER DEFAULT 0
        );
    """)

    # Applications table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id INTEGER NOT NULL,
            seeker_id INTEGER NOT NULL,
            note TEXT,
            resume_filename TEXT,
            applied_at TEXT,
            status TEXT
        );
    """)

    # Activity log
    cur.execute("""
        CREATE TABLE IF NOT EXISTS activity_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            user_type TEXT NOT NULL,
            action TEXT NOT NULL,
            metadata TEXT,
            timestamp TEXT
        );
    """)

    conn.commit()
    conn.close()

    logger.info("Storage initialized.")




def insert(table: str, row: dict) -> int:
    conn = get_conn()
    cur = conn.cursor()

    columns = ", ".join(row.keys())
    placeholders = ", ".join(["?"] * len(row))

    sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
    cur.execute(sql, list(row.values()))
    conn.commit()

    new_id = cur.lastrowid
    conn.close()

    return new_id


def fetch_one(table: str, where: dict) -> dict | None:
    conn = get_conn()
    cur = conn.cursor()

    cond = " AND ".join([f"{k}=?" for k in where])
    sql = f"SELECT * FROM {table} WHERE {cond} LIMIT 1"

    cur.execute(sql, list(where.values()))
    row = cur.fetchone()

    conn.close()
    if not row:
        return None

    colnames = [desc[0] for desc in cur.description]
    return dict(zip(colnames, row))


def fetch_many(table: str, where: dict | None = None, order_by: str | None = None, desc=False, **kwargs):
    # Support 'descending' as an alias for 'desc' for compatibility
    if 'descending' in kwargs:
        desc = kwargs['descending']
    conn = get_conn()
    cur = conn.cursor()

    sql = f"SELECT * FROM {table}"
    params = []

    if where:
        cond = " AND ".join([f"{k}=?" for k in where])
        sql += f" WHERE {cond}"
        params.extend(where.values())

    if order_by:
        sql += f" ORDER BY {order_by} {'DESC' if desc else 'ASC'}"

    cur.execute(sql, params)
    rows = cur.fetchall()
    colnames = [desc[0] for desc in cur.description]

    conn.close()

    return [dict(zip(colnames, r)) for r in rows]


def update(table: str, row_id: int, updates: dict):
    conn = get_conn()
    cur = conn.cursor()

    set_clause = ", ".join([f"{k}=?" for k in updates])
    sql = f"UPDATE {table} SET {set_clause} WHERE id=?"

    cur.execute(sql, list(updates.values()) + [row_id])
    conn.commit()
    conn.close()

def delete(table: str, row_id: int):
    conn = get_conn()
    cur = conn.cursor()

    sql = f"DELETE FROM {table} WHERE id=?"
    cur.execute(sql, (row_id,))
    conn.commit()
    conn.close()