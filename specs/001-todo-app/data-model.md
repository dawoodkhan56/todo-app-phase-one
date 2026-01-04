# Data Model: Todo In-Memory Python Console App

## Task Entity

### Fields
- **id**: integer, auto-incrementing, required
  - Unique identifier for each task
  - Generated automatically when a task is created
  - Used for referencing tasks in operations

- **title**: string, required
  - The main description of the task
  - Cannot be empty or None
  - Displayed when viewing task lists

- **description**: string, optional
  - Additional details about the task
  - Can be None or empty string
  - Optional field for extended task information

- **completed**: boolean, default false
  - Tracks whether the task is completed
  - Default value is False when task is created
  - Can be toggled between True and False

### Validation Rules
- Title must not be None or empty after stripping whitespace
- ID must be a positive integer
- Completed status must be a boolean value
- Description, if provided, should be a string

### State Transitions
- Task starts with `completed = False`
- Task state can transition to `completed = True` (mark complete)
- Task state can transition back to `completed = False` (mark incomplete)

### Relationships
- No relationships with other entities (standalone entity)