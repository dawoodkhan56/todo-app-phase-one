"""
Todo In-Memory Python Console App
Main CLI application with menu interface
"""

import sys
import os
# Add the src directory to the Python path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from services.task_service import TaskService


def display_menu():
    """
    Display the main menu options to the user
    """
    print("\n--- Todo In-Memory Python Console App ---")
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Mark task complete/incomplete")
    print("6. Exit application")
    print("----------------------------------------")


def get_user_choice():
    """
    Get and validate the user's menu choice

    Returns:
        int: The user's choice (1-6), or None if invalid
    """
    try:
        choice = int(input("Enter your choice (1-6): "))
        if 1 <= choice <= 6:
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            return None
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 6.")
        return None


def add_task(task_service):
    """
    Handle the task addition process

    Args:
        task_service (TaskService): The task service instance
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return

    description = input("Enter task description (optional, press Enter to skip): ").strip()

    try:
        task = task_service.add_task(title, description)
        print(f"Task added successfully with ID {task.id}: {task.title}")
    except ValueError as e:
        print(f"Error adding task: {e}")


def view_tasks(task_service):
    """
    Display all tasks

    Args:
        task_service (TaskService): The task service instance
    """
    print("\n--- All Tasks ---")
    tasks = task_service.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "Completed" if task.completed else "Incomplete"
        print(f"{task.id}. [{status}] {task.title}")
        if task.description:
            print(f"    Description: {task.description}")
    print(f"Total tasks: {len(tasks)}")


def update_task(task_service):
    """
    Handle the task update process

    Args:
        task_service (TaskService): The task service instance
    """
    print("\n--- Update Task ---")
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return

    task = task_service.get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return

    print(f"Current task: [{task.completed}] {task.title}")
    if task.description:
        print(f"Description: {task.description}")

    new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
    new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()

    # If user pressed Enter without typing anything, keep the current value
    if not new_title:
        new_title = None
    if not new_description:
        new_description = None

    # If user entered an empty string explicitly, use empty string
    if new_description == "":
        new_description = ""

    try:
        updated_task = task_service.update_task(task_id, new_title, new_description)
        if updated_task:
            print(f"Task updated successfully: {updated_task.title}")
        else:
            print("Failed to update task.")
    except ValueError as e:
        print(f"Error updating task: {e}")


def delete_task(task_service):
    """
    Handle the task deletion process

    Args:
        task_service (TaskService): The task service instance
    """
    print("\n--- Delete Task ---")
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return

    task = task_service.get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return

    print(f"Task to delete: [{task.completed}] {task.title}")
    confirm = input("Are you sure you want to delete this task? (y/N): ").strip().lower()

    if confirm in ['y', 'yes']:
        if task_service.delete_task(task_id):
            print(f"Task with ID {task_id} deleted successfully.")
        else:
            print("Failed to delete task.")
    else:
        print("Task deletion cancelled.")


def toggle_task_completion(task_service):
    """
    Handle toggling task completion status

    Args:
        task_service (TaskService): The task service instance
    """
    print("\n--- Toggle Task Completion ---")
    try:
        task_id = int(input("Enter task ID to toggle: "))
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return

    task = task_service.get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return

    status = "completed" if not task.completed else "incomplete"
    print(f"Task: {task.title}")
    print(f"Current status: {'Completed' if task.completed else 'Incomplete'}")

    confirm = input(f"Mark task as {status}? (Y/n): ").strip().lower()

    if confirm in ['', 'y', 'yes']:
        updated_task = task_service.toggle_task_completion(task_id)
        if updated_task:
            new_status = "Completed" if updated_task.completed else "Incomplete"
            print(f"Task marked as {new_status}.")
        else:
            print("Failed to update task completion status.")
    else:
        print("Operation cancelled.")


def main():
    """
    Main application function
    """
    print("Welcome to Todo In-Memory Python Console App")

    # Initialize the task service
    task_service = TaskService()

    while True:
        display_menu()
        choice = get_user_choice()

        if choice is None:
            continue  # Invalid input, show menu again

        if choice == 1:
            add_task(task_service)
        elif choice == 2:
            view_tasks(task_service)
        elif choice == 3:
            update_task(task_service)
        elif choice == 4:
            delete_task(task_service)
        elif choice == 5:
            toggle_task_completion(task_service)
        elif choice == 6:
            print("\nThank you for using Todo In-Memory Python Console App!")
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()