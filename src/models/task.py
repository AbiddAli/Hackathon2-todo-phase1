from dataclasses import dataclass

@dataclass
class TodoTask:
    """Represents a single task entry."""
    id: int
    title: str
    completed: bool = False
