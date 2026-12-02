from pathlib import Path

from src.browser_forensics.browser_database import (
    connect_to_browser_database,
    get_table_names,
    close_browser_database,
)

from src.browser_forensics.history_parser import (
    extract_history,
)

from src.browser_forensics.download_parser import (
    extract_downloads,
)

from src.browser_forensics.browser_analyzer import (
    analyze_browser_database,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATABASE_PATH = (
    PROJECT_ROOT
    / "sample_data"
    / "browser_history.db"
)


print("=" * 60)
print("DFIR TOOLKIT - BROWSER FORENSICS TEST")
print("=" * 60)


print("\n[1] Testing browser database connection...")

connection = connect_to_browser_database(
    DATABASE_PATH
)

assert connection is not None

print("PASS - Browser database connected successfully")


print("\n[2] Testing database table detection...")

tables = get_table_names(connection)

print(f"Tables found: {tables}")

assert "urls" in tables
assert "visits" in tables
assert "downloads" in tables

print("PASS - Browser database tables detected")


print("\n[3] Testing browser history extraction...")

history = extract_history(connection)

assert len(history) > 0

print(f"History records found: {len(history)}")

for entry in history:
    print(entry)

print("PASS - Browser history extracted successfully")


print("\n[4] Testing download extraction...")

downloads = extract_downloads(connection)

assert len(downloads) > 0

print(f"Download records found: {len(downloads)}")

for download in downloads:
    print(download)

print("PASS - Browser downloads extracted successfully")


print("\n[5] Testing history record structure...")

required_history_fields = [
    "id",
    "url",
    "title",
    "visit_count",
    "visit_time",
]

for field in required_history_fields:
    assert field in history[0]

print("PASS - History record structure is valid")


print("\n[6] Testing download record structure...")

required_download_fields = [
    "id",
    "target_path",
    "total_bytes",
    "start_time",
    "end_time",
]

for field in required_download_fields:
    assert field in downloads[0]

print("PASS - Download record structure is valid")


print("\n[7] Closing browser database...")

close_browser_database(connection)

print("PASS - Browser database closed successfully")


print("\n[8] Testing complete browser analysis...")

analysis = analyze_browser_database(
    DATABASE_PATH
)

assert analysis["history_count"] == 3
assert analysis["download_count"] == 2

assert len(analysis["history"]) == 3
assert len(analysis["downloads"]) == 2

assert analysis["database_path"] == str(
    DATABASE_PATH
)

print("PASS - Complete browser analysis successful")

print(
    f"History count: {analysis['history_count']}"
)

print(
    f"Download count: {analysis['download_count']}"
)


print("\n" + "=" * 60)
print("ALL BROWSER FORENSICS TESTS PASSED")
print("=" * 60)