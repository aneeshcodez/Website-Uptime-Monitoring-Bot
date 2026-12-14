import os
import sqlite3

def setup_db():
    os.makedirs("data",exist_ok=True)

    connect = sqlite3.connect("data/uptime.db")

    cursor = connect.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS status_changes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT NOT NULL,
    status TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sites (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT NOT NULL UNIQUE,
        current_status TEXT NOT NULL DEFAULT 'UP',
        failure_count INTEGER NOT NULL DEFAULT 0
    )
    """)

    connect.commit()
    connect.close()


def save_status(url,status):
    connect = sqlite3.connect("data/uptime.db")

    cursor = connect.cursor()

    cursor.execute("""
    INSERT INTO status_changes(url,status)
    VALUES(?,?)""",(url,status))

    connect.commit()
    connect.close()


