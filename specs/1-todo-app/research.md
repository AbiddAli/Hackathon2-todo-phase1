# Research: Phase I Todo App

## Decision: Python 3.13 Standard Library
**Rationale**: Python 3.13 provides robust built-in modules (`dataclasses`, `enum`, `uuid`, `datetime`) for creating clean OOP domain models without external dependencies. This aligns with the "Phase I" simplicity and "In-memory" constraints.

## Decision: In-memory Dictionary Storage
**Rationale**: A `dict[int, TodoTask]` in a Service singleton/manager provides O(1) lookup and state management sufficient for the session-based requirements of Phase I.

## Decision: Console Interaction Loop
**Rationale**: A `while True` loop with `input()` and numeric dispatching is the simplest way to implement the required CLI menu without external terminal UI libraries.

## Alternatives Considered
- **SQLite**: Rejected because Phase I explicitly forbids persistence beyond in-memory.
- **Rich library**: Rejected to minimize external dependencies in the initial setup.
