"""Command-line entry point."""

import argparse

from .service import add_task, complete_task, list_tasks


def main():
    parser = argparse.ArgumentParser(description="Manage a small task list")
    parser.add_argument("--file", default="tasks.json", help="JSON data file")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="Add a task")
    add.add_argument("title")
    list_command = commands.add_parser("list", help="List tasks")
    status = list_command.add_mutually_exclusive_group()
    status.add_argument("--completed", dest="completed", action="store_const", const=True,
                        default=None, help="List only completed tasks")
    status.add_argument("--incomplete", dest="completed", action="store_const", const=False,
                        help="List only incomplete tasks")
    complete = commands.add_parser("complete", help="Mark a task complete")
    complete.add_argument("id", type=int)
    args = parser.parse_args()

    try:
        if args.command == "add":
            task = add_task(args.file, args.title)
            print(f"Added task {task['id']}: {task['title']}")
        elif args.command == "complete":
            task = complete_task(args.file, args.id)
            print(f"Completed task {task['id']}: {task['title']}")
        else:
            for task in list_tasks(args.file, completed=args.completed):
                mark = "x" if task["completed"] else " "
                print(f"[{mark}] {task['id']}: {task['title']}")
    except ValueError as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
