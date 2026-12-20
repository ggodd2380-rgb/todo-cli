import json
from pathlib import Path

from models import Task


def load_tasks(path):
    try:
        with Path(path).open(encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            items = data.get("tasks", [])
        else:
            items = data
        if not isinstance(items, list):
            return []
        return [Task.from_dict(item) for item in items]
    except (FileNotFoundError, json.JSONDecodeError, TypeError, ValueError, KeyError):
        return []


def save_tasks(path, tasks, next_id=None):
    if next_id is None:
        next_id = max((t.id for t in tasks), default=0) + 1
    with Path(path).open("w", encoding="utf-8") as f:
        json.dump({"next_id": next_id,
                   "tasks": [task.to_dict() for task in tasks]}, f, indent=2)


def next_task_id(path):
    try:
        with Path(path).open(encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict) and type(data.get("next_id")) is int:
            return max(data["next_id"], max((t.id for t in load_tasks(path)), default=0) + 1)
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return max((task.id for task in load_tasks(path)), default=0) + 1
