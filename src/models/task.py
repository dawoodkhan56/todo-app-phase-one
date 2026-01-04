"""
Task data model for the Todo In-Memory Python Console App
"""

class Task:
    """
    Represents a single todo item with id, title, description, and completion status
    """

    def __init__(self, task_id, title, description="", completed=False):
        """
        Initialize a Task instance

        Args:
            task_id (int): Unique identifier for the task
            title (str): The main description of the task (required)
            description (str): Additional details about the task (optional)
            completed (bool): Whether the task is completed (default: False)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or None")

        if not isinstance(completed, bool):
            raise ValueError("Completed status must be a boolean")

        self.id = task_id
        self.title = title.strip()
        self.description = description if description is not None else ""
        self.completed = completed

    def __str__(self):
        """
        String representation of the task
        """
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}. {self.title}"

    def to_dict(self):
        """
        Convert task to dictionary representation
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    def update(self, title=None, description=None):
        """
        Update task properties

        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            self.title = title.strip()

        if description is not None:
            self.description = description if description is not None else ""