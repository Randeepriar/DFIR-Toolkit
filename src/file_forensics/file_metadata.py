from pathlib import Path
from datetime import datetime


def get_file_metadata(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    stat = file_path.stat()

    return {
        "file_name": file_path.name,
        "file_path": str(file_path),
        "file_size": stat.st_size,
        "created_time": datetime.fromtimestamp(
            stat.st_ctime
        ).isoformat(),
        "modified_time": datetime.fromtimestamp(
            stat.st_mtime
        ).isoformat(),
        "accessed_time": datetime.fromtimestamp(
            stat.st_atime
        ).isoformat(),
        "extension": file_path.suffix.lower(),
    }