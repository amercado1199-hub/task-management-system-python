from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)


def add_task(tasks, title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)

        task = {
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False
        }

        tasks.append(task)
        print("Task added successfully!")

    except ValueError as e:
        print(e)


def mark_task_as_complete(tasks, index):
    try:
        if 0 <= index < len(tasks):
            tasks[index]["completed"] = True
            print("Task marked as complete!")
        else:
            print("Invalid task number")
    except Exception:
        print("Invalid input")


def view_pending_tasks(tasks):
    for i, task in enumerate(tasks):
        if not task["completed"]:
            print(f"{i}. {task['title']} (Due: {task['due_date']})")


def calculate_progress(tasks):
    if len(tasks) == 0:
        return 0

    completed_tasks = 0
    for task in tasks:
        if task["completed"]:
            completed_tasks += 1

    return (completed_tasks / len(tasks)) * 100
