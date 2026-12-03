"""Operations on task records."""

from .storage import load_tasks, save_tasks
from datetime import date


def add_task(path, title, priority="medium", due=None):
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty")
    if priority not in ("low", "medium", "high"):
        raise ValueError("Priority must be low, medium, or high")
    if due is not None:
        try:
            if date.fromisoformat(due).isoformat() != due:
                raise ValueError
        except ValueError:
            raise ValueError("Due date must be a valid YYYY-MM-DD date") from None
    tasks = load_tasks(path)
    next_id = max((task["id"] for task in tasks), default=0) + 1
    task = {"id": next_id, "title": title, "completed": False}
    if priority != "medium":
        task["priority"] = priority
    if due is not None:
        task["due"] = due
    tasks.append(task)
    save_tasks(path, tasks)
    return task


def list_tasks(path, completed=None, priority=None, overdue=False, today=None):
    tasks = load_tasks(path)
    if completed is not None:
        tasks = [task for task in tasks if task["completed"] == completed]
    if priority is not None:
        tasks = [task for task in tasks if task.get("priority", "medium") == priority]
    if overdue:
        cutoff = (today or date.today()).isoformat()
        tasks = [task for task in tasks if not task["completed"] and task.get("due") and task["due"] < cutoff]
    return tasks


def complete_task(path, task_id):
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(path, tasks)
            return task
    raise ValueError(f"Task {task_id} not found")
