import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")


def get_db_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        connection_timeout=5
    )

    return connection

def get_or_create_user(username):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users (username)
            VALUES (%s)
            ON DUPLICATE KEY UPDATE user_id = user_id
            """,
            (username,)
        )

        cursor.execute(
            "SELECT user_id FROM users WHERE username = %s",
            (username,)
        )

        user_id = cursor.fetchone()[0]

        connection.commit()

        return user_id

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def save_snapshot(
    username,
    total_solved,
    easy_solved,
    medium_solved,
    hard_solved
):
    user_id = get_or_create_user(username)

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO statistics_snapshots (
                user_id,
                total_solved,
                easy_solved,
                medium_solved,
                hard_solved
            )
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                user_id,
                total_solved,
                easy_solved,
                medium_solved,
                hard_solved
            )
        )

        snapshot_id = cursor.lastrowid

        connection.commit()

        return snapshot_id

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

def get_user_history(username):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT
                u.username,
                s.snapshot_id,
                s.total_solved,
                s.easy_solved,
                s.medium_solved,
                s.hard_solved,
                s.recorded_at
            FROM statistics_snapshots s
            JOIN users u
                ON s.user_id = u.user_id
            WHERE u.username = %s
            ORDER BY s.recorded_at ASC,
                     s.snapshot_id ASC
            """,
            (username,)
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()