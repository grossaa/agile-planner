import json
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8")


def add_task(title, priority="Medium", status="Backlog"):
    tasks = load_tasks()
    tasks.append({"title": title, "priority": priority, "status": status})
    save_tasks(tasks)
    print(f"Добавлена задача: {title}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("Список задач пуст.")
        return
    for i, task in enumerate(tasks, 1):
        print(f"{i}. [{task['status']}] {task['title']} (приоритет: {task['priority']})")


def move_task(index, new_status):
    tasks = load_tasks()
    if 1 <= index <= len(tasks):
        tasks[index - 1]["status"] = new_status
        save_tasks(tasks)
        print("Статус изменён.")
    else:
        print("Неверный номер задачи.")


if __name__ == "__main__":
    add_task("Настроить Git-репозиторий", "High", "Done")
    add_task("Создать структуру WBS", "Medium", "In Progress")
    add_task("Подготовить отчёт", "Low", "Backlog")
    list_tasks()