# Specification: Todo Domain Skill

## Purpose
Provide a robust, in-memory domain skill for managing a list of Todo items, supporting basic CRUD operations and status transitions.

## Responsibilities
- Manage the lifecycle of Todo items (Create, Read, Update Status, Delete).
- Maintain data integrity of the in-memory store.
- Validate input data (e.g., non-empty titles).

## Input/Output Schema
- **Todo Object**: `{id: UUID, title: str, status: Enum(PENDING, COMPLETED), created_at: datetime}`
- **Create**: Input `(title: str)` -> Output `Todo`
- **List**: Input `(filter_status: Optional[Status])` -> Output `List[Todo]`
- **Update Status**: Input `(id: UUID, status: Status)` -> Output `Todo`
- **Delete**: Input `(id: UUID)` -> Output `bool`

## Constraints
- Python 3.13+ OOP implementation.
- In-memory state only (no persistence in Phase I).
- Thread-safe operations (via basic locking if necessary, though single-threaded is assumed for simple CLI).
- No external dependencies beyond standard library.
