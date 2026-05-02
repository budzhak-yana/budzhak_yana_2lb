import json
import sys
from pathlib import Path


TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if not TASKS_FILE.exists():
        return []

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)
    except (json.JSONDecodeError, OSError):
        return []

    if not isinstance(tasks, list):
        return []

    return [str(task) for task in tasks]


def save_tasks(tasks):
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def add_task(text):
    text = text.strip()

    if not text:
        print("Текст завдання не може бути порожнім")
        return False

    tasks = load_tasks()
    tasks.append(text)
    save_tasks(tasks)

    print("Завдання додано")
    return True


def show_tasks():
    tasks = load_tasks()

    if not tasks:
        print("Список завдань порожній")
        return

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def edit_task(index, new_text):
    tasks = load_tasks()
    new_text = new_text.strip()

    if index < 0 or index >= len(tasks):
        print("Невірний номер завдання")
        return False

    if not new_text:
        print("Новий текст завдання не може бути порожнім")
        return False

    tasks[index] = new_text
    save_tasks(tasks)

    print("Завдання оновлено")
    return True


def delete_task(index):
    tasks = load_tasks()

    if index < 0 or index >= len(tasks):
        print("Невірний номер завдання")
        return False

    deleted_task = tasks.pop(index)
    save_tasks(tasks)

    print(f"Завдання видалено: {deleted_task}")
    return True


def print_help():
    print("Використання:")
    print("  python taskhub_cli.py add <текст>     додати завдання")
    print("  python taskhub_cli.py show            показати завдання")
    print("  python taskhub_cli.py edit <номер> <новий текст>")
    print("  python taskhub_cli.py delete <номер>  видалити завдання")


def main():
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Вкажіть текст завдання")
            return
        add_task(" ".join(sys.argv[2:]))

    elif command in ("show", "list"):
        show_tasks()

    elif command == "edit":
        if len(sys.argv) < 4:
            print("Вкажіть номер і новий текст завдання")
            return

        try:
            index = int(sys.argv[2]) - 1
        except ValueError:
            print("Номер завдання має бути числом")
            return

        edit_task(index, " ".join(sys.argv[3:]))

    elif command in ("delete", "remove"):
        if len(sys.argv) < 3:
            print("Вкажіть номер завдання")
            return

        try:
            index = int(sys.argv[2]) - 1
        except ValueError:
            print("Номер завдання має бути числом")
            return

        delete_task(index)

    elif command in ("help", "-h", "--help"):
        print_help()

    else:
        print("Невідома команда")
        print_help()


if __name__ == "__main__":
    main()
