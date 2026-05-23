from datetime import datetime

class Task:
    """
    Represents a task in the SmartTask API.
    """

    def __init__(self, id, title, description="", priority="medium"):
        self.id = id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = "pending"
        self.created_at = datetime.utcnow().isoformat()

    def to_dict(self):
        """
        Converts the Task object into a dictionary for JSON responses.
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "created_at": self.created_at
        }
