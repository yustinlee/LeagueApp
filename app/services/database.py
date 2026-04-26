import sqlite3
from datetime import datetime

DB_NAME = "league.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
            puuid TEXT PRIMARY KEY,
            gameName TEXT,
            tagLine TEXT,
            last_updated TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matches (
            match_id TEXT PRIMARY KEY,
            game_mode TEXT,
            game_duration INTEGER,
            timestamp INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS match_players (
            match_id TEXT,
            puuid TEXT,
            main_puuid TEXT,
            team_id INTEGER,
            win INTEGER,
            kills INTEGER,
            deaths INTEGER,
            assists INTEGER,
            PRIMARY KEY (match_id, puuid, main_puuid)
        )
    """)

    conn.commit()
    conn.close()


def save_player(data: dict):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO players (puuid, gameName, tagLine, last_updated)
        VALUES (?, ?, ?, ?)
    """, (
        data.get("puuid"),
        data.get("gameName"),
        data.get("tagLine"),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def player_exists(puuid: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM players WHERE puuid = ?", (puuid,))
    exists = cursor.fetchone() is not None

    conn.close()
    return exists


def match_exists(match_id: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM matches WHERE match_id = ?", (match_id,))
    exists = cursor.fetchone() is not None

    conn.close()
    return exists


def save_match(match_data: dict, main_puuid: str):
    conn = get_connection()
    cursor = conn.cursor()

    info = match_data["info"]
    metadata = match_data["metadata"]
    match_id = metadata["matchId"]

    # Save match
    cursor.execute("""
        INSERT OR IGNORE INTO matches (match_id, game_mode, game_duration, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        match_id,
        info.get("gameMode"),
        info.get("gameDuration"),
        info.get("gameCreation")
    ))

    participants = info.get("participants", [])

    main_team = None
    for p in participants:
        if p["puuid"] == main_puuid:
            main_team = p.get("teamId")
            break

    if main_team is None:
        conn.close()
        return

    for p in participants:
        if p.get("teamId") != main_team:
            continue

        cursor.execute("""
            INSERT OR IGNORE INTO match_players
            (match_id, puuid, main_puuid, team_id, win, kills, deaths, assists)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            match_id,
            p.get("puuid"),
            main_puuid,
            p.get("teamId"),
            1 if p.get("win") else 0,
            p.get("kills"),
            p.get("deaths"),
            p.get("assists"),
        ))

    conn.commit()
    conn.close()