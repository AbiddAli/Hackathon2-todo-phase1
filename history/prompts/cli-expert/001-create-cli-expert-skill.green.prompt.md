---
id: 2
title: "Create CLI Expert Skill"
stage: "green"
date_iso: "2025-12-30"
surface: "agent"
model: "claude-sonnet-4.5-20250929"
feature: "cli-expert"
branch: "main"
user: "srt"
command: "create skill"
labels: ["cli", "python", "ui"]
links:
  spec: "specs/cli-expert/spec.md"
  plan: "specs/cli-expert/plan.md"
  tasks: "specs/cli-expert/tasks.md"
  adr: "null"
  pr: "null"
files_yaml:
  - "specs/cli-expert/spec.md"
  - "specs/cli-expert/plan.md"
  - "specs/cli-expert/tasks.md"
  - "src/domain/todo_domain.py"
  - "src/cli/interface.py"
  - "main.py"
tests_yaml:
  - "cli-manual-test"
prompt_text: |
  Create **strong, automatic, reviewable skills** strictly following these rules...
response_text: |
  I've implemented the CLI Expert Skill.
  1. Created specification, plan, and tasks.
  2. Implemented the CLI interface in `src/cli/interface.py`.
  3. Created the domain logic in `src/domain/todo_domain.py`.
  4. Added `main.py` as the entry point.
outcome: "Success. CLI Expert Skill implemented with full governance artifacts."
evaluation: "Artifacts are correctly linked and directory structure is maintained."
---
