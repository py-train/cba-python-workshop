# Module 2: Modular Python Application Design

**Duration:** 2 hours

## Outcome

Participants transform a procedural script into a structured Python package with clearer boundaries.

## Flow

### From script to package — 20 minutes

- Identify problems in the starter implementation.
- Separate input/output, parsing, analysis, and presentation.
- Introduce the `src/` layout and package boundaries.

### Functions and separation of concerns — 25 minutes

- Design small, composable functions.
- Use explicit inputs and return values.
- Avoid global state and hidden side effects.
- Apply basic single-responsibility thinking.

### Domain modeling with dataclasses — 25 minutes

- Convert raw dictionaries into `Incident` objects.
- Use `@dataclass` for lightweight domain models.
- Add default values and derived properties.
- Discuss when a dictionary is sufficient and when a domain object helps.

### Type hints and modern Python tooling — 20 minutes

- Use annotations such as `list[Incident]`, `dict[str, int]`, and `Optional`.
- Introduce `Literal`, `TypedDict`, or simple protocols where appropriate.
- Run a lightweight static check with tools such as Ruff, Pyright, or mypy.

### Refactoring lab — 30 minutes

- Refactor a deliberately messy `analyzer.py`.
- Move functionality into `models.py`, `parser.py`, and `analysis.py`.
- Improve naming and function boundaries.
- Compare the original and refactored designs.

## Key Concepts

- **Dataclasses:** `from dataclasses import dataclass`
- **Type hints:** `def func(x: int) -> str:`
- **Src layout:** `src/package_name/`
- **Separation of concerns:** Parsing vs. analysis vs. presentation

## Deliverables

- Structured Python package with `src/` layout.
- Domain models using dataclasses.
- Refactored, modular codebase.

## Links

- [Back to Main README](../README.md)
- [Detailed Agenda](../detailed_agenda.md)
- [Previous Module: Data Engineering](../mod01_data_engg/README.md)
- [Next Module: Testing and Observability](../mod03_testing/README.md)