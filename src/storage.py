
import json
from pathlib import Path
from datetime import datetime, timezone


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
HISTORY_FILE = DATA_DIR / "case_history.json"


def load_history():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not HISTORY_FILE.exists():
        return []

    try:
        with HISTORY_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def save_case(target, category, risk, score, details=""):
    history = load_history()

    case = {
        "id": len(history) + 1,
        "date": datetime.now(timezone.utc).astimezone().isoformat(
            timespec="seconds"
        ),
        "target": str(target),
        "category": str(category),
        "risk": str(risk),
        "score": int(score),
        "details": str(details)
    }

    history.insert(0, case)

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with HISTORY_FILE.open("w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)

    return case


def clear_history():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with HISTORY_FILE.open("w", encoding="utf-8") as file:
        json.dump([], file, ensure_ascii=False, indent=4)
