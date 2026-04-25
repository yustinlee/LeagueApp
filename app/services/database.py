import sqlite3
from datetime import datetime, timedelta

DB_NAME = "league.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            gameName TEXT,
            tagLine TEXT,
            puuid TEXT UNIQUE,
            last_updated TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def get_player(gameName: str, tagLine: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT gameName, tagLine, puuid, last_updated
        FROM players
        WHERE gameName = ? AND tagLine = ?
    """, (gameName, tagLine))

    row = cursor.fetchone()
    conn.close()

    if not row:
        return None

    gameName, tagLine, puuid, last_updated = row

    if last_updated:
        last_updated = datetime.fromisoformat(last_updated)
        if datetime.now() - last_updated > timedelta(hours=1):
            return None

    return {
        "gameName": gameName,
        "tagLine": tagLine,
        "puuid": puuid
    }


def save_player(data: dict):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO players (gameName, tagLine, puuid, last_updated)
        VALUES (?, ?, ?, ?)
    """, (
        data.get("gameName"),
        data.get("tagLine"),
        data.get("puuid"),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()