import sqlite3
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATABASE_PATH = (
    PROJECT_ROOT
    / "sample_data"
    / "browser_history.db"
)


connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()


print("Creating browser database...")


cursor.execute(
    """
    CREATE TABLE urls (
        id INTEGER PRIMARY KEY,
        url TEXT NOT NULL,
        title TEXT,
        visit_count INTEGER
    )
    """
)


cursor.execute(
    """
    CREATE TABLE visits (
        id INTEGER PRIMARY KEY,
        url INTEGER NOT NULL,
        visit_time INTEGER
    )
    """
)


cursor.execute(
    """
    CREATE TABLE downloads (
        id INTEGER PRIMARY KEY,
        target_path TEXT,
        total_bytes INTEGER,
        start_time INTEGER,
        end_time INTEGER
    )
    """
)


cursor.execute(
    """
    INSERT INTO urls
    (id, url, title, visit_count)
    VALUES
    (1, 'https://example.com', 'Example Website', 3),
    (2, 'https://github.com', 'GitHub', 5),
    (3, 'https://www.google.com', 'Google', 10)
    """
)


cursor.execute(
    """
    INSERT INTO visits
    (id, url, visit_time)
    VALUES
    (1, 1, 13400000000000000),
    (2, 2, 13400000010000000),
    (3, 3, 13400000020000000)
    """
)


cursor.execute(
    """
    INSERT INTO downloads
    (id, target_path, total_bytes, start_time, end_time)
    VALUES
    (
        1,
        'C:\\Users\\HP\\Downloads\\sample.pdf',
        102400,
        13400000030000000,
        13400000040000000
    ),
    (
        2,
        'C:\\Users\\HP\\Downloads\\document.docx',
        204800,
        13400000050000000,
        13400000060000000
    )
    """
)


connection.commit()
connection.close()


print(f"Browser database created: {DATABASE_PATH}")