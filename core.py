from models import Task
from storage import load_tasks, next_task_id, save_tasks


def add_task(path, title):
    tasks = load_tasks(path)
    task = Task(next_task_id(path), title)
    tasks.append(task)
    save_tasks(path, tasks, task.id + 1)
    return task


def list_tasks(path, filter="all"):
    if filter not in {"all", "open", "done"}:
        raise ValueError("filter must be all, open, or done")
    tasks = load_tasks(path)
    if filter == "open":
        return [t for t in tasks if not t.done]
    if filter == "done":
        return [t for t in tasks if t.done]
    return tasks


def _find(path, task_id):
    tasks = load_tasks(path)
    for task in tasks:
        if task.id == task_id:
            return tasks, task
    raise ValueError(f"Unknown task id: {task_id}")


def complete_task(path, task_id):
    tasks, task = _find(path, task_id)
    task.done = True
    save_tasks(path, tasks, next_task_id(path))
    return task


def remove_task(path, task_id):
    tasks, task = _find(path, task_id)
    tasks.remove(task)
    save_tasks(path, tasks, next_task_id(path))
    return task
