# To-Do List Application (Console-based)
# Author: [Your Name]
# Internship Task 2

# File name where tasks will be stored
TODO_FILE = "tasks.txt"


def load_tasks():
    """Load tasks from the file into a list."""
    try:
        with open(TODO_FILE, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
        return tasks
    except FileNotFoundError:
        # If file doesn’t exist, return an empty list
        return []


def save_tasks(tasks):
    """Save the list of tasks to the file."""
    with open(TODO_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\n📭 No tasks found!\n")
    else:
        print("\n📝 Your To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print()


def add_task(tasks):
    """Add a new task."""
    task = input("Enter a new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("✅ Task added successfully!\n")
    else:
        print("⚠️ Task cannot be empty.\n")


def remove_task(tasks):
    """Remove a task by number."""
    view_tasks(tasks)
    if not tasks:
        return
    try:
        task_num = int(input("Enter the task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"🗑️ Task '{removed}' removed successfully!\n")
        else:
            print("⚠️ Invalid task number.\n")
    except ValueError:
        print("⚠️ Please enter a valid number.\n")


def main():
    """Main function for the to-do list app."""
    tasks = load_tasks()
    while True:
        print("====== TO-DO LIST MENU ======")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")
        print("=============================")

        choice = input("Choose an option (1-4): ").strip()
        print()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("👋 Exiting To-Do List App. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
