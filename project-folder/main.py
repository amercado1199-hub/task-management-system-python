from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress
)

tasks = []

while True:
    print("\n--- Task Manager ---")
    print("1. Add Task")
    print("2. Mark Task Complete")
    print("3. View Pending Tasks")
    print("4. View Progress")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        title = input("Title: ")
        description = input("Description: ")
        due_date = input("Due Date: ")

        add_task(tasks, title, description, due_date)

    elif choice == "2":
        try:
            index = int(input("Enter task number (starting at 0)"))
            mark_task_as_complete(tasks, index)
        except ValueError:
            print("Please enter a valid number")

    elif choice == "3":
        view_pending_tasks(tasks)

    elif choice == "4":
        progress = calculate_progress(tasks)
        print(f"Progress: {progress:.2f}% complete")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")