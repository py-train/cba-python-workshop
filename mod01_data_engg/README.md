# Module 1: Pythonic Data Engineering Foundations

**Duration:** 2 hours

## Outcome

Participants convert raw incident data into useful summaries using idiomatic Python.

## Flow

### Project kickoff and baseline challenge — 15 minutes

- Introduce the Incident Analyzer.
- Run the incomplete starter application.
- Demonstrate the desired final experience.
- Establish the "build, run, improve" rhythm.

### Environment and project bootstrap — 15 minutes

- Create a `.venv`.
- Install dependencies.
- Introduce `requirements.txt` or `pyproject.toml`.
- Verify the repository and test commands.

### Data ingestion lab — 30 minutes

- Read JSON and CSV records.
- Work with nested dictionaries and lists.
- Handle file paths using `pathlib`.
- Introduce basic data normalization.

### Pythonic collection processing — 35 minutes

- List and dictionary comprehensions.
- `Counter` and `defaultdict`.
- `enumerate`, `zip`, `sorted`, `any`, and `all`.
- Generator expressions for memory-efficient processing.
- Discuss readability versus overly compressed code.

### Team challenge: build the first report — 25 minutes

- Count incidents by severity.
- Group incidents by service or owner.
- Identify unresolved or high-priority records.
- Demonstrate results from the terminal.

## Key Concepts

- **Comprehensions:** `[x for x in items if condition]`
- **Counter:** `from collections import Counter`
- **Defaultdict:** `from collections import defaultdict`
- **Pathlib:** `from pathlib import Path`
- **Generator expressions:** `(x for x in items)`

## Deliverables

- Working data ingestion script.
- First summary report (counts by severity).
- Grouped incidents by service or owner.

## Links

- [Back to Main README](../README.md)
- [Detailed Agenda](../detailed_agenda.md)
- [Next Module: Modular Design](../mod02_modular/README.md)