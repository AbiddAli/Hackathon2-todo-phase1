# Tasks: Phase I Todo App

**Input**: Design documents from `/specs/1-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure `src/`, `src/models/`, `src/services/`, `src/cli/`, `tests/`
- [X] T002 [P] Configure Python 3.13 project environment
- [X] T003 [P] Configure pytest in repository root

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and base models

- [X] T004 Define `TodoTask` entity in `src/models/task.py`
- [X] T005 [P] Setup base `TaskManager` interface in `src/services/task_manager.py`
- [X] T006 [P] Implement base `ValidationError` and `TaskNotFoundError` in `src/services/task_manager.py`

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Add and List Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to create tasks and view the current list.

**Independent Test**: Add "Test Task", list tasks, verify "Test Task" is present with ID 1.

### Implementation for User Story 1

- [X] T007 [US1] Implement `add_task` logic in `src/services/task_manager.py`
- [X] T008 [US1] Implement `list_tasks` logic in `src/services/task_manager.py`
- [X] T009 [US1] Create basic CLI menu loop in `src/cli/menu.py`
- [X] T010 [US1] Implement "Add Task" prompt in `src/cli/menu.py`
- [X] T011 [US1] Implement "View Tasks" display in `src/cli/menu.py`
- [X] T012 [US1] Create entry point in `src/main.py` to launch `src/cli/menu.py`

**Checkpoint**: User Story 1 functional (MVP).

---

## Phase 4: User Story 2 - Toggle Task Status (Priority: P2)

**Goal**: Allow users to mark tasks as completed or incomplete.

**Independent Test**: Toggle an existing task ID, view list, verify status changed (e.g., [ ] -> [X]).

### Implementation for User Story 2

- [X] T013 [US2] Implement `toggle_task` logic in `src/services/task_manager.py`
- [X] T014 [US2] Implement "Toggle Task" prompt and validation in `src/cli/menu.py`

**Checkpoint**: User Story 2 functional.

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Allow users to remove tasks from the in-memory list.

**Independent Test**: Delete a task ID, view list, verify task is gone.

### Implementation for User Story 3

- [X] T015 [US3] Implement `delete_task` logic in `src/services/task_manager.py`
- [X] T016 [US3] Implement "Delete Task" prompt and validation in `src/cli/menu.py`

**Checkpoint**: User Story 3 functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and clean code standards.

- [X] T017 [P] Perform final validation of all edge cases (empty titles, non-numeric IDs)
- [X] T018 Code cleanup and docstrings in `src/`
- [X] T019 [P] Run and verify `quickstart.md` steps
- [X] T020 [P] Ensure all code adheres to Clean Code and OOP principles for Judge Brain review

---

## Dependencies & Execution Order

### Phase Dependencies
- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1.
- **User Stories (Phase 3-5)**: Depend on Phase 2. Can be implemented sequentially (P1 -> P2 -> P3).
- **Polish (Phase 6)**: Depends on all stories being complete.

### Parallel Opportunities
- T002 and T003 can run in parallel.
- T005 and T006 can run in parallel.
- T017, T019, and T020 can run in parallel.

---

## Implementation Strategy

### MVP First
1. Complete Setup + Foundational.
2. Complete User Story 1 (Add/List).
3. Validate and Verify.

### Sequential Delivery
1. US1 (P1)
2. US2 (P2)
3. US3 (P3)
