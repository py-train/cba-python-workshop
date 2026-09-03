# Python from Scripts to Software

Build a production-style CLI application in 8 hours.

This workshop takes Python learners who have completed basic online courses and guides them through building a tested, modular, command-line application. Participants will develop an **Incident Analyzer** that reads JSON or CSV records, validates and analyzes them, exposes useful commands, and optionally provides a lightweight API.

The structure deliberately uses modules, separation of concerns, testing, and a `src/`-based project layout because these practices help make Python projects easier to extend and test reliably.

## Objective

Build a practical Python application in a single, high-energy workshop by progressively moving from **Pythonic data processing** to a tested, modular, command-line application.


## Entry Challenges

What fun is a workshop if it doesn't present a challenge even before starting! So here it is: [Entry Challenge](./challenges/README.md)


## Workshop Structure

| Module | Title | Duration |
|--------|-------|----------|
| 1 | Pythonic Data Engineering Foundations | 2 hours |
| 2 | Modular Python Application Design | 2 hours |
| 3 | Resilient Code with Testing and Observability | 2 hours |
| 4 | Productizing the Application | 2 hours |

## Links

- [Detailed Agenda](./detailed_agenda.md)
- [Module 1: Pythonic Data Engineering Foundations](./mod01_data_engg/README.md)
- [Module 2: Modular Python Application Design](./mod02_modular/README.md)
- [Module 3: Resilient Code with Testing and Observability](./mod03_testing/README.md)
- [Module 4: Productizing the Application](./mod04_prod/README.md)

## Intended Audience

- Python learners who have completed basic online courses.
- Developers who can already write simple scripts using variables, conditionals, loops, functions, and collections.
- Learners who want to move from notebooks or single-file scripts toward application development.
- Software engineers, testers, data professionals, DevOps engineers, and aspiring backend developers.
- Participants comfortable with basic Git, command-line usage, and installing Python packages.

## Pre-Work

Participants should complete a short pre-work exercise covering:

- Python installation and virtual environments.
- Basic functions and collection types.
- Reading a small JSON or CSV file.
- Running a Python script from the terminal.

## Expected Takeaways

By the end of the workshop, participants will have:

- Built a working **Incident Analyzer CLI** from a starter repository.
- Used Pythonic collection processing with comprehensions, `Counter`, `defaultdict`, `enumerate`, `zip`, `sorted`, and generator expressions.
- Applied modular design using packages, modules, functions, dataclasses, and type hints.
- Processed JSON, CSV, and text-based input.
- Implemented validation, exception handling, and structured logging.
- Written unit tests with `pytest`, fixtures, parametrization, and test-driven refinements.
- Created a multi-command CLI using `argparse` or Typer.
- Refactored a monolithic script into a maintainable application structure.
- Practised debugging, code review, pair programming, and incremental delivery.
- Optionally exposed the application through a FastAPI endpoint or added persistence with SQLite.

## Repository Structure

```text
incident-analyzer/
├── README.md
├── detailed_agenda.md
|
├── enviornment.yml
├── requirements.txt
|
├── mod01_data_engg
│   └── README.md
│   └── src/
│   └── ...
├── mod02_modular
│   └── README.md
│   └── src/
│   └── ...
├── mod03_testing
│   └── README.md
│   └── src/
│   └── ...
├── mod04_prod
│   └── README.md
│   └── ...
|
├── starter/
│   ├── pyproject.toml
│   └── src/
│       └── incident_analyzer/
│           └── ...
└── solutions/
    └── ...
```
