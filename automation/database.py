import sqlite3
import os
from config import DB_PATH


def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company TEXT NOT NULL,
                location TEXT NOT NULL,
                link TEXT NOT NULL UNIQUE
            )
        """)

def save_jobs(jobs):
    if not jobs:
        return []

    inserted_jobs = []

    with get_connection() as conn:
        for job in jobs:
            try:
                conn.execute("""
                    INSERT INTO jobs (title, company, location, link)
                    VALUES (?, ?, ?, ?)
                """, (
                    job["title"],
                    job["company"],
                    job["location"],
                    job["link"]
                ))
                inserted_jobs.append(job)
            except sqlite3.IntegrityError:
                pass

    return inserted_jobs
