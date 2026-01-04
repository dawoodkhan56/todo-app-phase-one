# Quickstart Guide: Todo In-Memory Python Console App

## Getting Started

1. Ensure Python 3.13+ is installed on your system
2. Clone or download the repository
3. Navigate to the project directory
4. Run the application with: `python src/cli/main.py`

## Basic Usage

When the application starts, you'll see a menu with the following options:
1. Add a new task
2. View all tasks
3. Update a task
4. Delete a task
5. Mark task complete/incomplete
6. Exit application

### Adding a Task
1. Select option 1 from the menu
2. Enter the task title when prompted
3. Optionally enter a description when prompted
4. The task will be added with a unique ID and "Incomplete" status

### Viewing Tasks
1. Select option 2 from the menu
2. All tasks will be displayed with their ID, title, description, and completion status

### Updating a Task
1. Select option 3 from the menu
2. Enter the task ID when prompted
3. Enter the new title and description when prompted
4. The task will be updated in the list

### Deleting a Task
1. Select option 4 from the menu
2. Enter the task ID when prompted
3. The task will be removed from the list

### Marking Task Complete/Incomplete
1. Select option 5 from the menu
2. Enter the task ID when prompted
3. The completion status will be toggled

### Exiting
1. Select option 6 from the menu
2. The application will close

## Error Handling

- If you enter an invalid menu choice, you'll see a friendly error message and be prompted again
- If you enter an invalid task ID, you'll see an error message and be prompted again
- The application handles all errors gracefully without crashing