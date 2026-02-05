# Feature Specification: Phase I Todo In-Memory Console App

**Feature Branch**: `1-todo-app`
**Created**: 2025-12-30
**Status**: Draft
**Input**: User description: "$ARGUMENTS"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add and List Tasks (Priority: P1)

As a user, I want to be able to add a new task by providing a title and then see it in a list of all my tasks so that I can keep track of what I need to do.

**Why this priority**: Core functionality of a todo app. Delivers the primary value of capturing and viewing tasks.

**Independent Test**: Can be tested by adding a task with title "Buy Milk" and verifying that "Buy Milk" appears in the output when listing all tasks.

**Acceptance Scenarios**:

1. **Given** the app is started, **When** the user selects "Add Task" and enters "Buy Milk", **Then** the system confirms creation.
2. **Given** at least one task has been added, **When** the user selects "View Tasks", **Then** the system displays a list including the task title and its pending status.

---

### User Story 2 - Toggle Task Status (Priority: P2)

As a user, I want to mark tasks as completed or incomplete so that I can see my progress and differentiate between active and finished work.

**Why this priority**: High value for task management; allows the user to track progress beyond just "existing" tasks.

**Independent Test**: Can be tested by selecting an existing task ID and toggling it, then verifying the status changed from [ ] to [X] or vice versa in the task list.

**Acceptance Scenarios**:

1. **Given** a pending task exists at ID 1, **When** the user toggles ID 1, **Then** the task's status is changed to completed.
2. **Given** a completed task exists at ID 1, **When** the user toggles ID 1, **Then** the task's status is changed back to pending.

---

### User Story 3 - Delete Tasks (Priority: P3)

As a user, I want to remove tasks from my list so that I can clean up entries that are no longer relevant.

**Why this priority**: Necessary for long-term usability, preventing the in-memory list from becoming cluttered with irrelevant old tasks.

**Independent Test**: Can be tested by adding a task, deleting its ID, and verifying it no longer appears in the list.

**Acceptance Scenarios**:

1. **Given** a task exists at ID 1, **When** the user deletes ID 1, **Then** the system confirms the deletion.
2. **Given** a task has been deleted, **When** the user selects "View Tasks", **Then** that task is no longer displayed.

---

### Edge Cases

- **Empty Title**: What happens when the user tries to add a task without a title? (System MUST reject and show error).
- **Invalid ID**: How does the system handle an ID that doesn't exist or is not a number? (System MUST show a clear error message).
- **Out of Range Menu Choice**: How does the system handle a menu selection outside 1-5? (System MUST prompt again for a valid choice).
- **No Tasks**: What happens when viewing tasks with an empty list? (System MUST show a "No tasks found" message).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to create new tasks with a non-empty title string.
- **FR-002**: System MUST assign a unique numerical identifier (ID) to each new task.
- **FR-003**: System MUST maintain the list of tasks in memory during the execution lifetime.
- **FR-004**: System MUST display a list of all tasks including their ID, completion status, and title.
- **FR-005**: System MUST allow users to toggle the status of a task by its ID.
- **FR-006**: System MUST allow users to permanently delete a task by its ID.
- **FR-007**: System MUST validate all numerical inputs to ensure they are integers.
- **FR-008**: System MUST provide a main menu interaction loop with a clear "Exit" option.

### Key Entities *(include if feature involves data)*

- **TodoTask**: Represents a single item of work. Attributes: `id` (Unique integer), `title` (String), `completed` (Boolean).
- **TaskList**: A collection of `TodoTask` entities managed in-memory by the service layer.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task and have it reflected in the list in under 10 seconds.
- **SC-002**: 100% of invalid user inputs (empty titles, non-numeric IDs) are caught and handled with an error message.
- **SC-003**: Task state is accurately reflected 100% of the time after a toggle or delete operation.
- **SC-004**: The system processes menu transitions and task operations instantly (<100ms) within the memory constraints.
