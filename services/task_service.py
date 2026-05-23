from models.task import Task

class TaskService:
    """
    Business logic layer for task management.
    Uses in-memory storage for demo purposes.
    """

    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def get_all_tasks(self, status=None):
        """
        Returns all tasks.
        If status is provided, returns only tasks matching that status.
        """
        if status:
            return [
                task.to_dict()
                for task in self.tasks
                if task.status == status
            ]

        return [task.to_dict() for task in self.tasks]

    def get_task_by_id(self, task_id):
        """
        Finds a task using its ID.
        Returns None if the task does not exist.
        """
        for task in self.tasks:
            if task.id == task_id:
                return task.to_dict()

        return None

    def create_task(self, data):
        """
        Creates a task object and stores it in memory.
        """
        task = Task(
            id=self.next_id,
            title=data["title"],
            description=data.get("description", ""),
            priority=data.get("priority", "medium")
        )

        self.tasks.append(task)
        self.next_id += 1

        return task.to_dict()

    def mark_task_completed(self, task_id):
        """
        Updates task status from pending to completed.
        """
        for task in self.tasks:
            if task.id == task_id:
                task.status = "completed"
                return task.to_dict()

        return None

    def delete_task(self, task_id):
        """
        Deletes a task from memory.
        """
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                return True

        return False
