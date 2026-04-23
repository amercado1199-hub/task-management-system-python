def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Invalid title")
    if len(title) == 0:
        raise ValueError("Invalid title")
    if len(title.strip()) == 0:
        raise ValueError("Invalid title")
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Invalid description")
    if len(description) == 0:
        raise ValueError("Invalid description")
    if len(description.strip()) == 0:
        raise ValueError("Invalid description")
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Invalid due date")
    if len(due_date) == 0:
        raise ValueError("Invalid due date")
    if len(due_date.strip()) == 0:
        raise ValueError("Invalid due date")
    return True

