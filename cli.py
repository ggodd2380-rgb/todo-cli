import argparse
import sys

from core import add_task, complete_task, list_tasks, remove_task


def main(argv=None):
    parser = argparse.ArgumentParser(description="Command-line todo manager")
    parser.add_argument("--file", default="tasks.json", help="task JSON file")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="add a task")
    add.add_argument("title")
    listing = sub.add_parser("list", help="list tasks")
    listing.add_argument("--filter", choices=("all", "open", "done"), default="all")
    done = sub.add_parser("done", help="complete a task")
    done.add_argument("id", type=int)
    remove = sub.add_parser("remove", help="remove a task")
    remove.add_argument("id", type=int)
    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            task = add_task(args.file, args.title)
            print(f"Added #{task.id}: {task.title}")
        elif args.command == "list":
            tasks = list_tasks(args.file, args.filter)
            if not tasks:
                print("No tasks.")
            for task in tasks:
                print(f"[{ 'x' if task.done else ' '}] #{task.id} {task.title}")
        elif args.command == "done":
            task = complete_task(args.file, args.id)
            print(f"Completed #{task.id}: {task.title}")
        else:
            task = remove_task(args.file, args.id)
            print(f"Removed #{task.id}: {task.title}")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
