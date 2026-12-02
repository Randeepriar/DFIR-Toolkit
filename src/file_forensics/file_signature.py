from pathlib import Path


FILE_SIGNATURES = {
    b"\x25\x50\x44\x46": "PDF",
    b"\x89\x50\x4e\x47": "PNG",
    b"\xff\xd8\xff": "JPEG",
    b"\x50\x4b\x03\x04": "ZIP/DOCX/XLSX/PPTX",
    b"\x4d\x5a": "Windows Executable",
    b"\x47\x49\x46\x38": "GIF",
}


def detect_file_signature(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    with open(file_path, "rb") as file:
        header = file.read(16)

    for signature, file_type in FILE_SIGNATURES.items():
        if header.startswith(signature):
            return file_type

    return "Unknown"