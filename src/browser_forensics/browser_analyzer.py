from pathlib import Path

from .browser_database import (
    connect_to_browser_database,
    close_browser_database,
)

from .history_parser import extract_history
from .download_parser import extract_downloads


def analyze_browser_database(database_path):
    database_path = Path(database_path)

    connection = connect_to_browser_database(
        database_path
    )

    try:
        history = extract_history(connection)
        downloads = extract_downloads(connection)

        return {
            "database_path": str(database_path),
            "history_count": len(history),
            "download_count": len(downloads),
            "history": history,
            "downloads": downloads,
        }

    finally:
        close_browser_database(connection)