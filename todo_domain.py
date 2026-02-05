from enum import Enum
from dataclasses import dataclass, field
from uuid import UUID, uuid4
from datetime import datetime, timezone
from typing import List, Optional, Dict


class TodoStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"


class TodoError(Exception):
    """Base class for todo domain exceptions."""
    pass


class TodoNotFoundError(TodoError):
    """Raised when a todo item cannot be found."""
    pass


class ValidationError(TodoError):
    """Raised when input validation fails."""
    pass


@dataclass(frozen=True)
class Todo:
    id: UUID
    title: str
    status: TodoStatus = TodoStatus.PENDING
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class TodoService:
    def __init__(self):
        self._todos: Dict[UUID, Todo] = {}

    def add_todo(self, title: str) -> Todo:
        if not title or not title.strip():
            raise ValidationError("Title cannot be empty")

        todo_id = uuid4()
        todo = Todo(id=todo_id, title=title.strip())
        self._todos[todo_id] = todo
        return todo

    def get_all(self, status: Optional[TodoStatus] = None) -> List[Todo]:
        todos = list(self._todos.values())
        if status:
            todos = [t for t in todos if t.status == status]
        return sorted(todos, key=lambda t: t.created_at)

    def update_status(self, todo_id: UUID, status: TodoStatus) -> Todo:
        if todo_id not in self._todos:
            raise TodoNotFoundError(f"Todo with id {todo_id} not found")

        current_todo = self._todos[todo_id]
        updated_todo = Todo(
            id=current_todo.id,
            title=current_todo.title,
            status=status,
            created_at=current_todo.created_at
        )
        self._todos[todo_id] = updated_todo
        return updated_todo

    def delete_todo(self, todo_id: UUID) -> bool:
        if todo_id not in self._todos:
            raise TodoNotFoundError(f"Todo with id {todo_id} not found")

        del self._todos[todo_id]
        return True
