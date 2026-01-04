"""
Task service for the Todo In-Memory Python Console App
Manages in-memory storage and operations for tasks
"""

import sys
import os
# Add the src directory to the Python path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.task import Task


class TaskService:
    """
    Service class to manage tasks in memory
    """

    def __init__(self):
        """
        Initialize the task service with an empty list and ID counter
        """
        self.tasks = []  # List to store Task objects
        self.next_id = 1  # Auto-incrementing ID counter

    def add_task(self, title, description=""):
        """
        Add a new task to the in-memory storage

        Args:
            title (str): The title of the task
            description (str): The description of the task (optional)

        Returns:
            Task: The newly created task object
        """
        # Validate title is not empty
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        # Create a new task with the next available ID
        task = Task(self.next_id, title, description, False)
        self.tasks.append(task)
        self.next_id += 1  # Increment the ID counter for the next task
        return task

    def get_all_tasks(self):
        """
        Retrieve all tasks from memory

        Returns:
            list: List of all Task objects
        """
        return self.tasks

    def get_task_by_id(self, task_id):
        """
        Find a task by its ID

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Task: The task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id, title=None, description=None):
        """
        Update an existing task

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            Task: The updated task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.update(title, description)
            return task
        return None

    def delete_task(self, task_id):
        """
        Delete a task by its ID

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def toggle_task_completion(self, task_id):
        """
        Toggle the completion status of a task

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            Task: The updated task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = not task.completed
            return task
        return None

    def get_next_id(self):
        """
        Get the next available ID for a new task

        Returns:
            int: The next ID that will be assigned
        """
        return self.next_id