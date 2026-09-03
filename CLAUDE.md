# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

An 8-hour Python workshop ("Python from Scripts to Software") where participants build an **Incident Analyzer CLI** — a production-style command-line application that reads JSON/CSV incident records, validates and analyzes them, and exposes useful commands. The repo is a teaching scaffold: most source files contain skeleton functions with `TODO` comments and `pass` bodies that participants fill in progressively across four modules.

## Environment Setup

```bash
# pip (recommended)
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# conda alternative
conda env create -f enviornment.yml   # note: filename has a typo (enviornment)
conda activate incident-analyzer
```

Requires Python 3.10+.

## Commands

```bash
# Run entry-gate challenge tests (from within a challenge directory)
cd challenges/01_python_basics && pytest test_challenge.py -v

# Run starter app tests
cd starter && pytest src/test_analysis.py -v

# Linting and type checking
ruff check .
mypy .
```

## Architecture

The repo has three distinct areas:

### 1. Entry-Gate Challenges (`challenges/`)
Pre-work exercises participants complete before the workshop. Each challenge (`01_python_basics`, `02_data_wrangler`, `03_log_analysis`) is self-contained with `challenge.py` (implement here), `test_challenge.py` (read-only tests), and a `README.md`. Do not modify test files or function signatures.

### 2. Starter Application (`starter/`)
The main workshop project — an Incident Analyzer built progressively across modules:
- `src/parser.py` — data ingestion from JSON/CSV (Module 1)
- `src/analysis.py` — counting, filtering, reporting functions using `Counter`/comprehensions (Module 1)
- `src/models.py` — `Incident` dataclass and dict conversion (Module 2)
- `src/cli.py` — Typer-based CLI with `summary`, `search`, `report` subcommands (Module 4)
- `src/test_analysis.py` — pytest suite with fixtures (Module 3)
- `data/sample_incidents.json` — sample data with 5 incident records

The starter uses a `src/`-based layout configured in `pyproject.toml`. The CLI entry point is `incident_analyzer.cli:app`.

### 3. Module Guides (`mod01_data_engg/` through `mod04_prod/`)
Instructor-facing READMEs with lesson plans. Content only — no code.

## Key Conventions

- Solution files are named `_solution.py` and are gitignored — never commit them.
- Challenge test files are read-only; participants only edit `challenge.py`.
- Starter source files are intentionally incomplete (skeleton with `pass`). The TODO comments indicate which module each function is implemented in.
- The workshop uses `typer` for CLI, `pytest` for testing, `ruff` for linting, `mypy` for type checking.
