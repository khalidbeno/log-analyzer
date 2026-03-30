import json
from pathlib import Path
from typing import Any


def save_analysis_report(report: dict[str, Any], filename: str = "analysis_report.json") -> None:
    
    # Save the analysis report to a JSON file.
    
    path = Path(filename)

    with path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)