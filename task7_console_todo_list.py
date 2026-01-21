def show_menu():
    print("\nTo-Do List Menu")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Mark task as done")
    print("5. Exit")


def add_task(tasks):
    task = input("Enter task: ").strip()
    if task:
        tasks.append({"text": task, "done": False})
        print("Task added")
    else:
        print("Task cannot be empty")


def view_tasks(tasks):
    if not tasks:
        print("No tasks")
        return
    for i, t in enumerate(tasks, start=1):
        status = "Done" if t["done"] else "Pending"
        print(f"{i}. {t['text']} [{status}]")


def remove_task(tasks):
    if not tasks:
        print("No tasks to remove")
        return
    view_tasks(tasks)
    idx = input("Enter task number to remove: ").strip()
    if not idx.isdigit():
        print("Invalid number")
        return
    i = int(idx) - 1
    if 0 <= i < len(tasks):
        removed = tasks.pop(i)
        print(f"Removed: {removed['text']}")
    else:
        print("Out of range")


def mark_done(tasks):
    if not tasks:
        print("No tasks to mark")
        return
    view_tasks(tasks)
    idx = input("Enter task number to mark done: ").strip()
    if not idx.isdigit():
        print("Invalid number")
        return
    i = int(idx) - 1
    if 0 <= i < len(tasks):
        tasks[i]["done"] = True
        print("Marked as done")
    else:
        print("Out of range")


def main():
    tasks = []
    while True:
        show_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
