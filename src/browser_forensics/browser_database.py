import sqlite3
from pathlib import Path


def connect_to_browser_database(database_path):
    database_path = Path(database_path)

    if not database_path.exists():
        raise FileNotFoundError(
            f"Browser database not found: {database_path}"
        )

    connection = sqlite3.connect(
        database_path
    )

    return connection


def get_table_names(connection):
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        ORDER BY name
        """
    )

    tables = [
        row[0]
        for row in cursor.fetchall()
    ]

    return tables


def close_browser_database(connection):
    connection.close()