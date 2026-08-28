# Module 4: Productizing the Application

**Duration:** 2 hours

## Outcome

Participants turn the internal Python package into a usable developer-facing tool and complete a final showcase.

## Flow

### CLI design with `argparse` or Typer — 30 minutes

- Define subcommands such as:
  - `summary`
  - `search`
  - `report`
- Add positional arguments and options.
- Provide helpful `--help` output.
- Return meaningful exit codes.

### CLI integration lab — 25 minutes

- Connect the CLI layer to the core analysis functions.
- Keep command handlers thin.
- Separate business logic from formatting and terminal concerns.
- Add human-readable and CSV output modes.

### Choose-your-own extension — 30 minutes

- Teams select one stretch goal:
  - Add a FastAPI `/summary` endpoint.
  - Persist results with SQLite.
  - Generate an HTML report.
  - Add a new analytics command.
  - Process multiple input files.
  - Add richer filtering and sorting.
- Faster participants can add an extension while others polish the core application.

### Code review and refactoring sprint — 15 minutes

- Review project structure.
- Remove duplication.
- Improve naming and error messages.
- Run formatting, linting, and tests.

### Final demo and showcase — 20 minutes

- Each team demonstrates one user journey.
- Explain one design decision.
- Show one test and one handled failure case.
- Share possible next steps for production hardening.

## Key Concepts

- **CLI:** `argparse`, Typer, subcommands
- **FastAPI:** `from fastapi import FastAPI`
- **SQLite:** `import sqlite3`
- **Code review:** Naming, duplication, structure

## Deliverables

- Working CLI application.
- At least one stretch goal implementation.
- Final demo presentation.

## Links

- [Back to Main README](../README.md)
- [Detailed Agenda](../detailed_agenda.md)
- [Previous Module: Testing and Observability](../mod03_testing/README.md)