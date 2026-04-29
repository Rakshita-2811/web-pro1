import sqlite3

def create_connection():
    return sqlite3.connect("marketing.db")

def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS campaign (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        channel TEXT,
        impressions INTEGER,
        clicks INTEGER,
        conversions INTEGER
    )
    """)

    conn.commit()
    conn.close()