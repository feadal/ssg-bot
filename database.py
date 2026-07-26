import sqlite3

from config import DB_PATH


def init_db():
    connect = sqlite3.connect(DB_PATH)
    cursor = connect.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "user_id INTEGER PRIMARY KEY, "
        "full_name TEXT, "
        "username TEXT)"
    )
    connect.commit()
    cursor.close()
    connect.close()


def add_user(user_id, full_name, username):
    connect = sqlite3.connect(DB_PATH)
    cursor = connect.cursor()
    exists = cursor.execute("SELECT 1 FROM users WHERE user_id = ?", (user_id,)).fetchone()
    if exists is None:
        cursor.execute(
            "INSERT INTO users (user_id, full_name, username) VALUES (?, ?, ?)",
            (user_id, full_name, username),
        )
        connect.commit()
    cursor.close()
    connect.close()


def get_user_count():
    connect = sqlite3.connect(DB_PATH)
    cursor = connect.cursor()
    count = cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    cursor.close()
    connect.close()
    return count


def get_all_users_id():
    connect = sqlite3.connect(DB_PATH)
    cursor = connect.cursor()
    users = cursor.execute("SELECT user_id FROM users").fetchall()
    cursor.close()
    connect.close()
    return [user[0] for user in users]
