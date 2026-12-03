"""Command-line entry point."""

import argparse

from .service import add_task, complete_task, list_tasks


def main():
    parser = argparse.ArgumentParser(description="Manage a small task list")
    parser.add_argument("--file", default="tasks.json", help="JSON data file")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="Add a task")
    add.add_argument("title")
    add.add_argument("--priority", choices=("low", "medium", "high"), default="medium")
    add.add_argument("--due", help="Due date in YYYY-MM-DD format")
    listing = commands.add_parser("list", help="List tasks")
    listing.add_argument("--priority", choices=("low", "medium", "high"))
    listing.add_argument("--overdue", action="store_true", help="List incomplete tasks past their due date")
    status = listing.add_mutually_exclusive_group()
    status.add_argument("--completed", action="store_const", const=True, dest="completed",
                        default=None, help="List only completed tasks")
    status.add_argument("--incomplete", action="store_const", const=False, dest="completed",
                        help="List only incomplete tasks")
    complete = commands.add_parser("complete", help="Mark a task complete")
    complete.add_argument("id", type=int)
    args = parser.parse_args()

    try:
        if args.command == "add":
            task = add_task(args.file, args.title, priority=args.priority, due=args.due)
            print(f"Added task {task['id']}: {task['title']}")
        elif args.command == "complete":
            task = complete_task(args.file, args.id)
            print(f"Completed task {task['id']}: {task['title']}")
        else:
            for task in list_tasks(args.file, completed=args.completed, priority=args.priority, overdue=args.overdue):
                mark = "x" if task["completed"] else " "
                details = []
                if task.get("priority", "medium") != "medium":
                    details.append(f"priority={task['priority']}")
                if task.get("due"):
                    details.append(f"due={task['due']}")
                suffix = f" ({', '.join(details)})" if details else ""
                print(f"[{mark}] {task['id']}: {task['title']}{suffix}")
    except ValueError as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
