from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

def add_task(tasks, title, description, due_date):
    if not validate_task_title(title):
        print("Invalid title")
        return

    if not validate_task_description(description):
        print("Invalid description")
        return

    if not validate_due_date(due_date):
        print("Invalid due date")
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added!")

def mark_task_as_complete(tasks, index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task number")

def view_pending_tasks(tasks):
    for i, task in enumerate(tasks):
        if not task["completed"]:
            print(f"{i}. {task['title']} (Due: {task['due_date']})")

def calculate_progress(tasks):
    if len(tasks) == 0:
        return 0

    completed = sum(1 for task in tasks if task["completed"])
    return (completed / len(tasks)) * 100