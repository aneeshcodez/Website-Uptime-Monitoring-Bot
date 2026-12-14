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

def get_site(url):
    connect = sqlite3.connect("data/uptime.db")
    cursor = connect.cursor()

    cursor.execute("""
        SELECT current_status, failure_count
        FROM sites
        WHERE url = ?
    """, (url,))

    result = cursor.fetchone()
    connect.close()

    return result

def add_site(url):
    connect = sqlite3.connect("data/uptime.db")
    cursor = connect.cursor()

    cursor.execute("""
        INSERT INTO sites (url)
        VALUES (?)
    """, (url,))

    connect.commit()
    connect.close()

def update_site(url, current_status, failure_count):
    connect = sqlite3.connect("data/uptime.db")
    cursor = connect.cursor()

    cursor.execute("""
        UPDATE sites
        SET current_status = ?, failure_count = ?
        WHERE url = ?
    """, (current_status, failure_count, url))

    connect.commit()
    connect.close()

'''
When you execute the SQL query, SQLite produces matching rows
fetchone() tells : "Give me the next one row from the query results."
fetchone() retrieves one row and converts it into a Python tuple.
'''


