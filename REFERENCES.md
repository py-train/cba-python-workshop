# References

Quick-access documentation for every library and module used in this workshop.

---

## Python Standard Library

| Module | Docs | Used in |
|--------|------|---------|
| `json` | https://docs.python.org/3/library/json.html | Module 1 — reading JSON incident files |
| `csv` | https://docs.python.org/3/library/csv.html | Module 1 — reading CSV incident files |
| `pathlib` | https://docs.python.org/3/library/pathlib.html | Module 1 — file path handling |
| `collections` | https://docs.python.org/3/library/collections.html | Module 1 — `Counter`, `defaultdict` |
| `dataclasses` | https://docs.python.org/3/library/dataclasses.html | Module 2 — `@dataclass`, `__post_init__` |
| `typing` | https://docs.python.org/3/library/typing.html | Module 2 — `Optional`, `List`, `Dict`, `Any` |
| `datetime` | https://docs.python.org/3/library/datetime.html | Module 2 — parsing `created_at` timestamps |
| `logging` | https://docs.python.org/3/library/logging.html | Module 3 — structured diagnostic logging |

---

## Third-Party — Core Application

| Library | Docs | Used in |
|---------|------|---------|
| `typer` | https://typer.tiangolo.com | Module 4 — CLI commands and options |
| `fastapi` | https://fastapi.tiangolo.com | Module 4 — REST API endpoints |
| `uvicorn` | https://www.uvicorn.org | Module 4 — ASGI server that runs FastAPI |
| `pydantic` | https://docs.pydantic.dev | Module 4 — request/response body validation |
| `duckdb` | https://duckdb.org/docs | Module 4 — embedded analytical database |
| `rich` | https://rich.readthedocs.io | Module 4 — terminal output formatting |
| `requests` | https://requests.readthedocs.io | Module 4 — `api_tester.py` HTTP client |

---

## Testing & Dev Tools

| Tool | Docs | Used in |
|------|------|---------|
| `pytest` | https://docs.pytest.org | Module 3 — test framework, fixtures, parametrize |
| `mypy` | https://mypy.readthedocs.io | Module 2 — static type checking |
| `ruff` | https://docs.astral.sh/ruff | All modules — linting and formatting |
| `jupyter` / `notebook` | https://jupyter.org/documentation | All modules — scratchpad notebooks |
