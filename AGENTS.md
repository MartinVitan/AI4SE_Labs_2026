# Repository guidance

## Purpose and layout

This repository contains course labs and their deliverables for AI for Software
Engineering. Work is organized by lab week, with assignment instructions and
the corresponding code, data, reports, and other outputs kept together:

- `Week_03_Prompting/` — prompt-framework experiments and evaluation.
- `Week_04_Requirements/` — requirements elicitation and refinement, including
  an agentic-network implementation.
- `Week_05_Designing/` — architecture proposals and discussion records.
- `Week_06_Implementation/` — implementation exercises, including a cloned
  Python package and repository-retrieval tasks.
- `Week_08_Dissecting/` — exercises inspecting and configuring coding
  assistants.
- `Assessments/` — assessments of lab work.
- `.github/skills/` — coding-assistant skill instructions.

The root `README.md` contains only the repository title; use the relevant
assignment file as the source of truth for a task's scope and required outputs.

## Technologies and execution

Python is used in multiple lab assignments. Technologies vary by assignment:
the repository includes examples using OpenAI and LangGraph, SQLite and CSV
evaluation, and sentence-transformer embeddings. Do not assume one shared
runtime, dependency set, or execution command for the whole repository. No
root-level Python dependency manifest or common test command was found.

For the cloned Week 06 package tests, run this from
`Week_06_Implementation/Assignments/Task_1/AI4SE_Playground/playground/`:

```sh
python -m unittest discover -s tests -v
```

Before changing code or generated results, check the instructions and existing
implementation in the affected assignment directory. Follow that assignment's
documented input/output format and preserve its required deliverables.

## Working conventions

- Keep changes within the relevant assignment and its expected deliverables;
  avoid modifying unrelated labs or assessment artifacts.
- Treat corpora, datasets, and recorded model outputs as task inputs/results.
  Change them only when the assignment or requested fix calls for it.
- Follow the local script's data handling and output format. Python examples
  use `pathlib` for filesystem paths and include JSON, CSV, and text outputs.
- Where a lab includes tests, use its existing test framework and conventions.
  The cloned package in Week 06 uses Python's `unittest`; its test command was
  verified from the package directory above.
- Match the surrounding file's style; there is no repository-wide formatter or
  linter configuration at the root.

## Sources for this guidance

- Repository purpose and layout: `README.md`, the week and `Assessments/`
  directory names, and the assignment instructions linked below.
- Week descriptions and expected deliverables: `Week_03_Prompting/Assignments/Task_1/Task_1.md`,
  `Week_04_Requirements/Task_1/Task_1.md`,
  `Week_05_Designing/Tasks/Task_1.md`,
  `Week_06_Implementation/Assignments/Task_2/Task_2.md`, and
  `Week_08_Dissecting/Assignments/readme.md`.
- Technologies: imports in `Week_04_Requirements/Task_1/oprav.py`,
  `Week_03_Prompting/Assignments/Task_4/task4_graph.py`, and
  `Week_06_Implementation/Assignments/Task_3/embedding.py`.
- Python path and output examples: `Week_04_Requirements/Task_1/load.py`,
  `Week_04_Requirements/Task_1/candidates.py`, and
  `Week_03_Prompting/Assignments/Task_2/task2_graph.py`.
- Test framework: `Week_06_Implementation/Assignments/Task_1/AI4SE_Playground/playground/tests/test_package.py`;
  the command is also recorded in `Week_06_Implementation/Assignments/Task_5/report5.txt`.
- Ignore patterns for Python caches, environments, and test artifacts:
  `.gitignore`.
