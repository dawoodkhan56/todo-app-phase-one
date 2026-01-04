#!/usr/bin/env python3
"""
Simple test script to isolate the encoding issue
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.models.task import Task

def test_task_str():
    print("Testing Task string representation...")

    # Create a task
    task = Task(1, "Test title", "Test description", False)
    print(f"Task created: {task.id}, {task.title}")

    # Try to print the string representation (this is likely where the error occurs)
    print(f"String representation: {str(task)}")

    # Try completed task
    task.completed = True
    print(f"Completed task: {str(task)}")

    print("Success!")

if __name__ == "__main__":
    test_task_str()