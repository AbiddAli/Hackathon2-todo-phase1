# Service Interface: TaskManager

## Methods

### add_task(title: str) -> TodoTask
- **Input**: `title` (non-empty string)
- **Output**: `TodoTask` instance
- **Exceptions**: `ValidationError` if title is empty

### list_tasks() -> List[TodoTask]
- **Output**: List of current tasks in memory

### toggle_task(task_id: int) -> TodoTask
- **Input**: `task_id` (integer)
- **Output**: Updated `TodoTask`
- **Exceptions**: `TaskNotFoundError` if ID not found

### delete_task(task_id: int) -> bool
- **Input**: `task_id` (integer)
- **Output**: True if deleted
- **Exceptions**: `TaskNotFoundError` if ID not found
