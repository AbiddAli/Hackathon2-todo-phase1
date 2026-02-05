# Data Model: Phase I Todo App

## Entities

### TodoTask
Represents a single task entry.

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| id | int | Unique identifier | Auto-incrementing, > 0 |
| title | str | Task description | Non-empty, stripped whitespace |
| completed | bool | Completion status | Defaults to False |

## State Transitions
- **Create**: (null) -> TodoTask (completed=False)
- **Toggle**: completed -> !completed
- **Delete**: TodoTask -> (removed from memory)
