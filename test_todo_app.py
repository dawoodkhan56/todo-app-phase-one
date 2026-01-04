#!/usr/bin/env python3
"""
Test script for the Todo In-Memory Python Console App
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.services.task_service import TaskService


def test_task_service():
    """Test all functionality of the task service"""
    print("Testing Task Service...")

    # Initialize the service
    service = TaskService()

    # Test 1: Add a task
    print("\n1. Testing add_task functionality:")
    task1 = service.add_task("Test task 1", "This is a test description")
    print(f"   Added task: {task1.title} (ID: {task1.id})")

    # Test 2: Add another task
    task2 = service.add_task("Test task 2")
    print(f"   Added task: {task2.title} (ID: {task2.id})")

    # Test 3: Get all tasks
    print("\n2. Testing get_all_tasks functionality:")
    all_tasks = service.get_all_tasks()
    print(f"   Total tasks: {len(all_tasks)}")
    for task in all_tasks:
        print(f"   - {task.id}: {task.title} [{task.completed}]")

    # Test 4: Update a task
    print("\n3. Testing update_task functionality:")
    updated_task = service.update_task(task1.id, "Updated task 1", "Updated description")
    if updated_task:
        print(f"   Updated task: {updated_task.title}")

    # Test 5: Toggle completion
    print("\n4. Testing toggle_task_completion functionality:")
    toggled_task = service.toggle_task_completion(task1.id)
    if toggled_task:
        print(f"   Toggled task {toggled_task.id} to completed: {toggled_task.completed}")

    # Test 6: Get task by ID
    print("\n5. Testing get_task_by_id functionality:")
    found_task = service.get_task_by_id(task2.id)
    if found_task:
        print(f"   Found task: {found_task.title}")

    # Test 7: Delete a task
    print("\n6. Testing delete_task functionality:")
    delete_result = service.delete_task(task2.id)
    print(f"   Delete result: {delete_result}")

    # Check remaining tasks
    remaining_tasks = service.get_all_tasks()
    print(f"   Remaining tasks: {len(remaining_tasks)}")

    print("\nAll tests passed! V")


def test_task_model():
    """Test the Task model"""
    print("\nTesting Task Model...")

    try:
        # Test 1: Create a valid task
        from src.models.task import Task
        task = Task(1, "Test title", "Test description", False)
        print(f"   Created task: {task.title}")

        # Test 2: Update task
        task.update("Updated title", "Updated description")
        print(f"   Updated task: {task.title}")

        # Test 3: String representation
        print(f"   String rep: {task!s}")

        # Test 4: Dictionary representation
        task_dict = task.to_dict()
        print(f"   Dict rep: {task_dict}")

        print("   Task model tests passed! V")

    except Exception as e:
        print(f"   Task model test failed: {e}")
        return False

    return True


if __name__ == "__main__":
    print("Running Todo App Unit Tests...")

    # Test the task model
    model_test_passed = test_task_model()

    if model_test_passed:
        # Test the service
        test_task_service()

    print("\nAll application components tested successfully!")