#!/usr/bin/env python3
"""
Demo script for the Todo In-Memory Python Console App
This script demonstrates all functionality of the app programmatically
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.services.task_service import TaskService


def demo_app():
    print("Welcome to Todo In-Memory Python Console App")
    print("=" * 50)

    # Initialize the service
    service = TaskService()

    print("\n1. Adding tasks...")
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs, fruits")
    print(f"   Added: {task1.title}")

    task2 = service.add_task("Finish project report")
    print(f"   Added: {task2.title}")

    task3 = service.add_task("Call mom", "Catch up on family news")
    print(f"   Added: {task3.title}")

    print(f"\n2. Current tasks ({len(service.get_all_tasks())} total):")
    for task in service.get_all_tasks():
        status = "Completed" if task.completed else "Incomplete"
        print(f"   {task.id}. [{status}] {task.title}")
        if task.description:
            print(f"       Description: {task.description}")

    print("\n3. Updating a task...")
    updated_task = service.update_task(task1.id, "Buy groceries - urgent!", "Milk, bread, eggs, fruits, vegetables")
    if updated_task:
        print(f"   Updated task {updated_task.id}: {updated_task.title}")

    print("\n4. Toggling task completion...")
    toggled_task = service.toggle_task_completion(task2.id)
    if toggled_task:
        status = "Completed" if toggled_task.completed else "Incomplete"
        print(f"   Task {toggled_task.id} is now {status}: {toggled_task.title}")

    print("\n5. Viewing all tasks after updates:")
    for task in service.get_all_tasks():
        status = "Completed" if task.completed else "Incomplete"
        print(f"   {task.id}. [{status}] {task.title}")

    print("\n6. Deleting a task...")
    delete_result = service.delete_task(task3.id)
    if delete_result:
        print(f"   Deleted task with ID {task3.id}")

    print(f"\n7. Final task list ({len(service.get_all_tasks())} remaining):")
    for task in service.get_all_tasks():
        status = "Completed" if task.completed else "Incomplete"
        print(f"   {task.id}. [{status}] {task.title}")

    print("\n8. Testing error handling...")
    # Try to get a non-existent task
    non_existent = service.get_task_by_id(999)
    if non_existent is None:
        print("   V Correctly handled request for non-existent task")

    # Try to update a non-existent task
    update_result = service.update_task(999, "New title")
    if update_result is None:
        print("   V Correctly handled update for non-existent task")

    # Try to delete a non-existent task
    delete_result = service.delete_task(999)
    if delete_result is False:
        print("   V Correctly handled deletion of non-existent task")

    print("\nDemo completed successfully! All functionality working as expected.")
    print("=" * 50)


if __name__ == "__main__":
    demo_app()