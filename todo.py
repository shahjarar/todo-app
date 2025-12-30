import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(tasks):
    title = input("Task title: ").strip()
    if title:
        due_date = input("Due date (YYYY-MM-DD, optional): ").strip()
        print("Priority: 1=High, 2=Medium, 3=Low (default: 2)")
        priority_input = input("Priority: ").strip()
        priority_map = {"1": "high", "2": "medium", "3": "low"}
        priority = priority_map.get(priority_input, "medium")
        tags_input = input("Tags (comma-separated, optional): ").strip()
        task = {"title": title, "completed": False, "priority": priority}
        if due_date:
            task["due_date"] = due_date
        if tags_input:
            task["tags"] = [t.strip() for t in tags_input.split(",") if t.strip()]
        tasks.append(task)
        save_tasks(tasks)
        print(f"Added: {title} [{priority}]")

def list_tasks(tasks, tag_filter=None):
    if not tasks:
        print("No tasks yet.")
        return
    if tag_filter:
        tasks = [t for t in tasks if tag_filter in t.get("tags", [])]
        if not tasks:
            print(f"No tasks with tag '{tag_filter}'.")
            return
    priority_order = {"high": 1, "medium": 2, "low": 3}
    sorted_tasks = sorted(tasks, key=lambda t: (t.get("completed", False), priority_order.get(t.get("priority", "medium"), 2)))
    for i, task in enumerate(sorted_tasks, 1):
        status = "[x]" if task["completed"] else "[ ]"
        due = f" (due: {task["due_date"]})" if task.get("due_date") else ""
        prio = task.get("priority", "medium")
        tags = f" <{', '.join(task.get("tags", []))}>" if task.get("tags") else ""
        print(f"{i}. {status} {task["title"]} [{prio}]{tags}{due}")

def complete_task(tasks):
    try:
        index = int(input("Task number to complete: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["completed"] = True
            save_tasks(tasks)
            print(f"Completed: {tasks[index]["title"]}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a number.")

def delete_task(tasks):
    try:
        index = int(input("Task number to delete: ")) - 1
        if 0 <= index < len(tasks):
            deleted = tasks.pop(index)
            save_tasks(tasks)
            print(f"Deleted: {deleted["title"]}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a number.")

def edit_task(tasks):
    try:
        index = int(input("Task number to edit: ")) - 1
        if 0 <= index < len(tasks):
            task = tasks[index]
            print(f"Editing: {task["title"]}")
            print("Leave blank to keep current value.")
            new_title = input(f"Title [{task["title"]}]: ").strip()
            new_due = input(f"Due date [{task.get("due_date", "")}]: ").strip()
            print("Priority: 1=High, 2=Medium, 3=Low")
            new_prio = input(f"Priority [{task.get("priority", "medium")}]: ").strip()
            new_tags = input(f"Tags [{', '.join(task.get("tags", []))}]: ").strip()
            if new_title:
                task["title"] = new_title
            if new_due:
                task["due_date"] = new_due
            elif new_due == "" and task.get("due_date"):
                del task["due_date"]
            if new_prio in ("1", "2", "3"):
                priority_map = {"1": "high", "2": "medium", "3": "low"}
                task["priority"] = priority_map[new_prio]
            if new_tags:
                task["tags"] = [t.strip() for t in new_tags.split(",") if t.strip()]
            elif new_tags == "" and task.get("tags"):
                del task["tags"]
            save_tasks(tasks)
            print("Task updated.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a number.")

def search_tasks(tasks):
    query = input("Search query: ").strip().lower()
    if not query:
        print("Please enter a search query.")
        return
    results = []
    for task in tasks:
        title_match = query in task["title"].lower()
        tag_match = any(query in tag.lower() for tag in task.get("tags", []))
        if title_match or tag_match:
            results.append(task)
    if not results:
        print(f"No tasks found matching '{query}'.")
    else:
        print(f"\nFound {len(results)} task(s):")
        priority_order = {"high": 1, "medium": 2, "low": 3}
        sorted_results = sorted(results, key=lambda t: (t.get("completed", False), priority_order.get(t.get("priority", "medium"), 2)))
        for i, task in enumerate(sorted_results, 1):
            status = "[x]" if task["completed"] else "[ ]"
            due = f" (due: {task["due_date"]})" if task.get("due_date") else ""
            prio = task.get("priority", "medium")
            tags = f" <{', '.join(task.get("tags", []))}>" if task.get("tags") else ""
            print(f"{i}. {status} {task["title"]} [{prio}]{tags}{due}")

def main():
    tasks = load_tasks()
    while True:
        print("\n=== Todo App ===")
        print("1. Add task")
        print("2. List tasks")
        print("3. List by tag")
        print("4. Search tasks")
        print("5. Complete task")
        print("6. Delete task")
        print("7. Edit task")
        print("8. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            tag = input("Tag to filter: ").strip()
            list_tasks(tasks, tag_filter=tag)
        elif choice == "4":
            search_tasks(tasks)
        elif choice == "5":
            complete_task(tasks)
        elif choice == "6":
            delete_task(tasks)
        elif choice == "7":
            edit_task(tasks)
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
