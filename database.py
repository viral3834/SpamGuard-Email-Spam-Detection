import sqlite3
import json
from datetime import datetime


# =================================
# 1. CONNECT TO DATABASE
# =================================

def connect_db():

    conn = sqlite3.connect("spamguard.db")

    return conn


# =================================
# 2. CREATE DATABASE TABLE
# =================================

def create_table():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            email TEXT,

            spam_score INTEGER,

            risk TEXT,

            keywords TEXT,

            urls TEXT,

            checked_at TEXT

        )
    """)

    conn.commit()

    conn.close()


# =================================
# 3. SAVE EMAIL ANALYSIS
# =================================

def save_analysis(email, result):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO email_history
        (email, spam_score, risk, keywords, urls, checked_at)

        VALUES (?, ?, ?, ?, ?, ?)
    """, (

        email[:200],

        result.get("spam_score", 0),

        result.get("risk", "Unknown"),

        json.dumps(result.get("keywords", [])),

        json.dumps(result.get("urls", [])),

        datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    ))

    conn.commit()

    conn.close()


# =================================
# 4. GET DETECTION HISTORY
# =================================

def get_history():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM email_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records


# =================================
# 5. CLEAR DETECTION HISTORY
# =================================

def clear_history():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("DELETE FROM email_history")

    conn.commit()

    conn.close()


# =================================
# 6. INITIALIZE DATABASE
# =================================

create_table()