import sys
from typing import List
from todo import Task
from storage import load_tasks, save_tasks

from typing import List, Optional


def next_id(tasks: List[Task]) -> int:
    if not tasks:
        return 1
    return max(t.id for t in tasks) + 1


def print_help() -> None:
    print(
        """
Day 3 - ToDo CLI (Python OOP + File I/O)

Commands:
  add "task title"     Add a new task
  list                List tasks
  done <id>            Mark a task as done
  undo <id>            Mark a task as not done
  delete <id>          Delete a task
  clear               Delete ALL tasks
  help                Show help

Examples:
  python3 main.py add "Finish Day 3 project"
  python3 main.py list
  python3 main.py done 2
"""
    )


def cmd_add(tasks: List[Task], title: str) -> None:
    title = title.strip()
    if not title:
        print("Task title cannot be empty.")
        return
    t = Task(id=next_id(tasks), title=title, done=False)
    tasks.append(t)
    save_tasks(tasks)
    print(f"✅ Added: [{t.id}] {t.title}")


def cmd_list(tasks: List[Task]) -> None:
    if not tasks:
        print("📭 No tasks yet. Add one using: python3 main.py add \"...\"")
        return

    print("\nYour Tasks:")
    for t in tasks:
        status = "Completed" if t.done else "⬜"
        print(f"  {status}  [{t.id}] {t.title}")
    print("")


def find_task(tasks: List[Task], task_id: int) -> Optional[Task]:
    for t in tasks:
        if t.id == task_id:
            return t
    return None



def cmd_done(tasks: List[Task], task_id: int, done_value: bool) -> None:
    t = find_task(tasks, task_id)
    if not t:
        print(f"Task id {task_id} not found.")
        return
    t.done = done_value
    save_tasks(tasks)
    msg = "✅ Done" if done_value else "↩️ Undone"
    print(f"{msg}: [{t.id}] {t.title}")


def cmd_delete(tasks: List[Task], task_id: int) -> None:
    t = find_task(tasks, task_id)
    if not t:
        print(f"Task id {task_id} not found.")
        return
    tasks.remove(t)
    save_tasks(tasks)
    print(f"🗑️ Deleted: [{t.id}] {t.title}")


def cmd_clear(tasks: List[Task]) -> None:
    save_tasks([])
    print("🧹 Cleared all tasks.")


def main() -> None:
    tasks = load_tasks()

    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1].lower()

    if command == "help":
        print_help()
        return

    if command == "add":
        if len(sys.argv) < 3:
            print("Please provide a task title.")
            print('Example: python3 main.py add "Buy milk"')
            return
        title = " ".join(sys.argv[2:])
        cmd_add(tasks, title)
        return

    if command == "list":
        cmd_list(tasks)
        return

    if command in ("done", "undo", "delete"):
        if len(sys.argv) < 3:
            print(f"Please provide an id.")
            print(f"Example: python3 main.py {command} 2")
            return
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("id must be a number (example: 2)")
            return

        if command == "done":
            cmd_done(tasks, task_id, True)
        elif command == "undo":
            cmd_done(tasks, task_id, False)
        else:
            cmd_delete(tasks, task_id)
        return

    if command == "clear":
        cmd_clear(tasks)
        return

    print(f"Unknown command: {command}")
    print_help()


if __name__ == "__main__":
    main()
