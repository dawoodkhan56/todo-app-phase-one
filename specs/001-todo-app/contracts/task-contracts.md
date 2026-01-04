# API Contracts: Todo In-Memory Python Console App

## Task Management Operations

### Add Task
- **Operation**: Create a new task in memory
- **Input**: title (string, required), description (string, optional)
- **Output**: task object with id, title, description, completed status
- **Errors**: Invalid input (title empty)

### View Tasks
- **Operation**: Retrieve all tasks from memory
- **Input**: None
- **Output**: List of task objects
- **Errors**: None

### Update Task
- **Operation**: Modify an existing task
- **Input**: task_id (integer), title (string), description (string)
- **Output**: Updated task object
- **Errors**: Task not found

### Delete Task
- **Operation**: Remove a task from memory
- **Input**: task_id (integer)
- **Output**: Success confirmation
- **Errors**: Task not found

### Toggle Task Completion
- **Operation**: Change the completion status of a task
- **Input**: task_id (integer)
- **Output**: Updated task object
- **Errors**: Task not found