class TodoTask:
    def __init__(self, task_id: int, title: str):
        self.id = task_id
        self.title = title
        self.completed = False

class TodoDomainAgent:
    """Manages the in-memory data store for tasks."""
    def __init__(self):
        self.tasks = {}
        self._next_id = 1

    def add_todo(self, title: str) -> TodoTask:
        task = TodoTask(self._next_id, title)
        self.tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_all_todos(self) -> list[TodoTask]:
        return list(self.tasks.values())

    def toggle_todo(self, task_id: int) -> bool:
        if task_id in self.tasks:
            self.tasks[task_id].completed = not self.tasks[task_id].completed
            return True
        return False

    def delete_todo(self, task_id: int) -> bool:
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False
