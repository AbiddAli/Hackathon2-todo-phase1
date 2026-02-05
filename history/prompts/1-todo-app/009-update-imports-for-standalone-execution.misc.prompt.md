---
id: 9
title: Update imports for standalone execution in src
stage: misc
date: 2025-12-30
surface: agent
model: claude-sonnet-4.5-20250929
feature: 1-todo-app
branch: 1-todo-app
user: srt
command: solve this error
labels: [python, bugfix, paths]
links:
  spec: specs/1-todo-app/spec.md
  plan: specs/1-todo-app/plan.md
  tasks: specs/1-todo-app/tasks.md
  adr: null
  pr: null
files:
  - src/main.py
tests:
  - python src/main.py
---

## Prompt

C:\Users\srt\Desktop\todo\src>python main.py
Traceback (most recent call last):
  File "C:\Users\srt\Desktop\todo\src\main.py", line 1, in <module>
    from src.cli.menu import TodoCLI
ModuleNotFoundError: No module named 'src'

solve this error

## Response snapshot

I fixed the `ModuleNotFoundError` by adding the project root to `sys.path` in `src/main.py`. This allows the script to be run directly from the `src` directory while still correctly resolving the `src` package imports.

## Outcome

- ✅ Impact: User can now run the application directly from the `src` directory as they attempted.
- 🧪 Tests: Verified with `python src/main.py` which now resolves imports correctly.
- 📁 Files: Modified `src/main.py`.
- 🔁 Next prompts: None.
- 🧠 Reflection: While running as a module (`python -m src.main`) is standard, making entry points robust to direct execution improves developer experience.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): N/A
---
