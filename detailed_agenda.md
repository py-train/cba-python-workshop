# Detailed Agenda

This document provides a tabular view of the 8-hour workshop flow.

## Overview

| Time | Module | Topic |
|------|--------|-------|
| 0:00–2:00 | Module 1 | Pythonic Data Engineering Foundations |
| 2:00–4:00 | Module 2 | Modular Python Application Design |
| 4:00–6:00 | Module 3 | Resilient Code with Testing and Observability |
| 6:00–8:00 | Module 4 | Productizing the Application |

## Module 1: Pythonic Data Engineering Foundations (2 hours)

| Duration | Activity | Outcome |
|----------|----------|---------|
| 15 min | Project kickoff and baseline challenge | Run the incomplete starter application |
| 15 min | Environment and project bootstrap | Create `.venv`, install dependencies |
| 30 min | Data ingestion lab | Read JSON and CSV records |
| 35 min | Pythonic collection processing | Use comprehensions, `Counter`, `defaultdict` |
| 25 min | Team challenge: build the first report | Count incidents, group by service |

## Module 2: Modular Python Application Design (2 hours)

| Duration | Activity | Outcome |
|----------|----------|---------|
| 20 min | From script to package | Separate input/output, parsing, analysis |
| 25 min | Functions and separation of concerns | Design small, composable functions |
| 25 min | Domain modeling with dataclasses | Convert dictionaries to `Incident` objects |
| 20 min | Type hints and modern Python tooling | Use annotations, run static checks |
| 30 min | Refactoring lab | Refactor messy `analyzer.py` |

## Module 3: Resilient Code with Testing and Observability (2 hours)

| Duration | Activity | Outcome |
|----------|----------|---------|
| 15 min | Failure-mode discovery | Feed missing files, malformed records |
| 25 min | Exception handling and validation | Use `try`/`except`, raise domain exceptions |
| 20 min | Logging and diagnostics | Replace `print()` with `logging` |
| 30 min | Testing fundamentals with `pytest` | Test pure analysis functions |
| 20 min | Parametrization and test-driven refinement | Use `@pytest.mark.parametrize` |
| 10 min | Debugging and quality challenge | Investigate a seeded defect |

## Module 4: Productizing the Application (2 hours)

| Duration | Activity | Outcome |
|----------|----------|---------|
| 30 min | CLI design with `argparse` or Typer | Define subcommands |
| 25 min | CLI integration lab | Connect CLI to core analysis functions |
| 30 min | Choose-your-own extension | Add FastAPI, SQLite, HTML report |
| 15 min | Code review and refactoring sprint | Review project structure |
| 20 min | Final demo and showcase | Demonstrate one user journey |

## Links

- [Back to Main README](./README.md)
- [Module 1: Pythonic Data Engineering Foundations](./mod01_data_engg/README.md)
- [Module 2: Modular Python Application Design](./mod02_modular/README.md)
- [Module 3: Resilient Code with Testing and Observability](./mod03_testing/README.md)
- [Module 4: Productizing the Application](./mod04_prod/README.md)