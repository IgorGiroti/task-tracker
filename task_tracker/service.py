"""Operations on task records."""

from .storage import load_tasks, save_tasks


def add_task(path, title):
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty")
    tasks = load_tasks(path)
    next_id = max((task["id"] for task in tasks), default=0) + 1
    task = {"id": next_id, "title": title, "completed": False}
    tasks.append(task)
    save_tasks(path, tasks)
    return task


def list_tasks(path, completed=None):
    tasks = load_tasks(path)
    if completed is None:
        return tasks
    return [task for task in tasks if task["completed"] == completed]


def complete_task(path, task_id):
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(path, tasks)
            return task
    raise ValueError(f"Task {task_id} not found")
