import json
from pathlib import Path
from typing import List
from todo import Task

DATA_FILE = Path(__file__).with_name("data.json")


def load_tasks() -> List[Task]:
    if not DATA_FILE.exists():
        return []

    try:
        raw = DATA_FILE.read_text(encoding="utf-8").strip()
        if not raw:
            return []
        data = json.loads(raw)
        if not isinstance(data, list):
            return []
        return [Task.from_dict(x) for x in data]
    except Exception:
        # If JSON is broken, don't crash the whole app
        return []


def save_tasks(tasks: List[Task]) -> None:
    data = [t.to_dict() for t in tasks]
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
