# Specification: CLI Expert Skill

## Overview
The CLI Expert Skill provides the primary user interface for the Todo application. It manages the interaction loop, displays the task list, and captures user input for domain operations.

## Requirements
- **Menu System**: A numeric-based menu (1-5) for navigation.
- **Task Display**: Formatted list showing ID, Completion Status `[ ]`/`[X]`, and Title.
- **Input Validation**:
  - Titles must be non-empty strings.
  - IDs must be valid integers and exist in the collection.
  - Menu choices must be within the defined range.
- **Domain Integration**: Call `TodoDomainAgent` for all data operations (Add, List, Update, Delete).
- **Graceful Termination**: Provide a clear "Exit" option.

## Acceptance Criteria
- [ ] User can add a task and see it in the list.
- [ ] User can toggle a task status.
- [ ] Invalid inputs (letters in ID fields, empty titles) generate clear error messages.
- [ ] The application remains in a loop until 'Exit' is selected.
