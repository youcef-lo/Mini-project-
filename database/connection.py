import sqlite3
import os

DB_FOLDER = "data"
DB_NAME = os.path.join(DB_FOLDER, "personnel.db")


def get_connection():
    if not os.path.exists(DB_FOLDER):
        os.makedirs(DB_FOLDER)

    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        birth_date TEXT,
        type TEXT NOT NULL,
        salary REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS professors (
        emp_id INTEGER PRIMARY KEY,
        specialty TEXT,
        rank TEXT,
        courses TEXT,
        admin_position TEXT,
        FOREIGN KEY(emp_id) REFERENCES employees(id) ON DELETE CASCADE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS administrators (
        emp_id INTEGER PRIMARY KEY,
        job_title TEXT,
        FOREIGN KEY(emp_id) REFERENCES employees(id) ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()
