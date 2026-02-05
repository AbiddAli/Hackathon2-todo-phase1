# Task List: Todo Domain Skill

- [ ] **Task 1: Define Domain Models and Exceptions**
  - [ ] Create `TodoStatus` Enum.
  - [ ] Create `Todo` dataclass.
  - [ ] Define `TodoError` and subclasses.
- [ ] **Task 2: Implement TodoService Core Logic**
  - [ ] `add_todo(title: str)` implementation.
  - [ ] `get_all(status: Optional[TodoStatus])` implementation.
  - [ ] `update_status(todo_id: UUID, status: TodoStatus)` implementation.
  - [ ] `delete_todo(todo_id: UUID)` implementation.
- [ ] **Task 3: Unit Testing**
  - [ ] Test successful creation and retrieval.
  - [ ] Test updating status of non-existent ID (expect error).
  - [ ] Test status filtering logic.
