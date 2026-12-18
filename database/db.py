import sqlite3
import os

from config import Config


def get_db_connection():

    connection = sqlite3.connect(Config.DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def init_db():

    database_directory = os.path.dirname(
        Config.DATABASE_PATH
    )

    os.makedirs(database_directory, exist_ok=True)

    connection = get_db_connection()

    schema_path = os.path.join(
        os.path.dirname(__file__),
        "schema.sql"
    )

    with open(schema_path, "r", encoding="utf-8") as file:

        schema = file.read()

    connection.executescript(schema)

    connection.close()

    print("ForenSight database initialized successfully.")