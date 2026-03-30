import json
from pathlib import Path


def parse_logs(file_path: str) -> list[dict]:
    
    # Load logs from a JSON file and return them as a list of dictionaries.
    
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {file_path}")

    if path.suffix.lower() != ".json":
        raise ValueError("Only JSON log files are supported.")

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Invalid log format: expected a list of log entries.")

    return data