---
id: 8
title: Fix ModuleNotFoundError for src
stage: misc
date: 2025-12-30
surface: agent
model: claude-sonnet-4.5-20250929
feature: 1-todo-app
branch: 1-todo-app
user: srt
command: fix error
labels: [python, bugfix, paths]
links:
  spec: specs/1-todo-app/spec.md
  plan: specs/1-todo-app/plan.md
  tasks: specs/1-todo-app/tasks.md
  adr: null
  pr: null
files:
  - null
tests:
  - null
---

## Prompt

C:\Users\srt\Desktop\todo\src>python main.py
Traceback (most recent call last):
  File "C:\Users\srt\Desktop\todo\src\main.py", line 1, in <module>
    from src.cli.menu import TodoCLI
ModuleNotFoundError: No module named 'src'

C:\Users\srt\Desktop\todo\src>
solve this error

## Response snapshot

Explained that the error is caused by running the script from the `src` subdirectory instead of the project root. Provided the correct command `python -m src.main` or `python src/main.py` from the root.

## Outcome

- ✅ Impact: User can now run the application.
- 🧪 Tests: N/A
- 📁 Files: None modified.
- 🔁 Next prompts: None.
- 🧠 Reflection: Python path issues are common when using absolute package imports (`from src...`). Standardizing on root-level execution is the correct SDD approach.

## Evaluation notes (flywheel)

- Failure modes observed: User error in execution path.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): N/A
---
