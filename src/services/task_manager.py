from typing import List, Dict, Optional
from src.models.task import TodoTask

class TodoError(Exception):
    """Base exception for Todo application errors."""
    pass

class ValidationError(TodoError):
    """Raised when input validation fails."""
    pass

class TaskNotFoundError(TodoError):
    """Raised when a requested task ID does not exist."""
    pass

class TaskManager:
    """Manages the in-memory life-cycle of Todo tasks."""
    def __init__(self):
        self._tasks: Dict[int, TodoTask] = {}
        self._next_id: int = 1

    def list_tasks(self) -> List[TodoTask]:
        """Returns a list of all current tasks."""
        return sorted(list(self._tasks.values()), key=lambda x: x.id)

    def add_task(self, title: str) -> TodoTask:
        """Creates and returns a new task."""
        if not title or not title.strip():
            raise ValidationError("Task title cannot be empty.")

        task = TodoTask(id=self._next_id, title=title.strip())
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def toggle_task(self, task_id: int) -> TodoTask:
        """Toggles the completion status of a task."""
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")

        task = self._tasks[task_id]
        task.completed = not task.completed
        return task

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task from memory."""
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")

        del self._tasks[task_id]
        return True
