import sqlite3

DB_NAME = "database/patients.db"


def create_tables():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_input TEXT,

        risk_level TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_history(user_input, risk_level):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO history (
        user_input,
        risk_level
    )
    VALUES (?, ?)
    """, (user_input, risk_level))

    conn.commit()
    conn.close()