tasks = []


def add_task():
    description = input("Enter task description: ").strip()
    if description:
        tasks.append({"description": description, "done": False})
        print("Task added.")
    else:
        print("Task description cannot be empty.")


def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for i, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"{i}. [{status}] {task['description']}")


def complete_task():
    view_tasks()
    if not tasks:
        return
    choice = input("Enter task number to mark complete: ").strip()
    if not choice.isdigit() or not (1 <= int(choice) <= len(tasks)):
        print("Invalid task number.")
        return
    tasks[int(choice) - 1]["done"] = True
    print("Task marked as complete.")


def delete_task():
    view_tasks()
    if not tasks:
        return
    choice = input("Enter task number to delete: ").strip()
    if not choice.isdigit() or not (1 <= int(choice) <= len(tasks)):
        print("Invalid task number.")
        return
    removed = tasks.pop(int(choice) - 1)
    print(f"Deleted: {removed['description']}")


def print_menu():
    print("\nTo-Do List Menu")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task as complete")
    print("4. Delete task")
    print("5. Exit")


def main():
    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
