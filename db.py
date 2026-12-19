
import sqlite3
from flask import current_app

DATABASE = "gorevler.db"


def get_db_connection():
    database = current_app.config.get("DATABASE", DATABASE)

    conn = sqlite3.connect(database)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()

    with open("schema.sql", "r", encoding="utf-8") as file:
        conn.executescript(file.read())

    conn.close()
