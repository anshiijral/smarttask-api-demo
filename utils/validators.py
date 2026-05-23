VALID_PRIORITIES = ["low", "medium", "high"]

def validate_task_payload(data):
    """
    Validates incoming task creation request data.
    Returns a list of validation errors.
    """
    errors = []

    title = data.get("title")
    priority = data.get("priority", "medium")

    if not title:
        errors.append("title is required")

    if title and len(title) > 80:
        errors.append("title cannot exceed 80 characters")

    if priority not in VALID_PRIORITIES:
        errors.append("priority must be one of: low, medium, high")

    return errors
