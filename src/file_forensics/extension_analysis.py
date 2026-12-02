from pathlib import Path


SUSPICIOUS_EXTENSIONS = {
    ".exe",
    ".dll",
    ".bat",
    ".cmd",
    ".ps1",
    ".vbs",
    ".js",
    ".scr",
    ".msi",
}


def analyze_extension(file_path):
    file_path = Path(file_path)

    extension = file_path.suffix.lower()

    return {
        "extension": extension,
        "suspicious_extension": extension in SUSPICIOUS_EXTENSIONS,
    }

