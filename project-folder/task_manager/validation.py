def validate_task_title(title):
    return isinstance(title, str) and len(title.strip()) > 0

def validate_task_description(description):
    return isinstance(description, str) and len(description.strip()) > 0

def validate_due_date(due_date):
# simple check (you can improve later)
    return isinstance(due_date, str) and len(due_date.strip()) > 0