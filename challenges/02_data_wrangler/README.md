# Challenge 02: Data Wrangler

You are given a list of dictionaries representing employee records. Each record
looks like this:

```python
{"name": "Alice", "department": "Engineering", "salary": 95000, "active": True}
```

Some records may have **missing keys** or **unexpected values**. Your functions
need to handle that gracefully.

Your task is to implement **seven functions** that clean, query, and transform
this data using only built-in Python — no imports needed.

---

## Functions to implement

### 1. `get_names(records: list[dict]) -> list[str]`

Return a list of all `"name"` values, in the same order they appear.

If a record is missing the `"name"` key, skip it.

### 2. `active_employees(records: list[dict]) -> list[dict]`

Return a list of records where `"active"` is `True`.

If a record has no `"active"` key, treat it as **not active**.

### 3. `salary_above(records: list[dict], threshold: int) -> list[str]`

Return a list of names of employees whose `"salary"` is strictly greater
than `threshold`.

Skip records that are missing `"name"` or `"salary"`.

### 4. `department_roster(records: list[dict]) -> dict[str, list[str]]`

Group employee names by department. Return a dictionary mapping each
department name to a list of names in that department.

Skip records missing `"name"` or `"department"`. Preserve order within each
department.

### 5. `average_salary(records: list[dict]) -> float`

Return the average salary across all records that have a `"salary"` key.

Return `0.0` if no records have a salary.

### 6. `update_salaries(records: list[dict], pct: float) -> list[dict]`

Return a **new** list of records where every salary is increased by `pct`
percent. For example, `pct=10` means a 10 % raise.

Records without a `"salary"` key should be included unchanged. The original
list and its dictionaries must **not** be modified.

### 7. `build_summary(records: list[dict]) -> dict`

Return a single dictionary with the following keys:

- `"total"` — total number of records.
- `"active_count"` — number of records where `"active"` is `True`.
- `"departments"` — a **sorted** list of unique department names.
- `"highest_salary"` — the highest salary value, or `0` if none exist.

---

## Examples

```python
records = [
    {"name": "Alice", "department": "Engineering", "salary": 95000, "active": True},
    {"name": "Bob", "department": "Marketing", "salary": 72000, "active": False},
    {"name": "Charlie", "department": "Engineering", "salary": 110000, "active": True},
    {"name": "Diana", "department": "Marketing", "salary": 68000, "active": True},
    {"name": "Eve", "department": "Design", "salary": 85000, "active": True},
]

get_names(records)
# ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve']

active_employees(records)
# [{'name': 'Alice', ...}, {'name': 'Charlie', ...}, {'name': 'Diana', ...}, {'name': 'Eve', ...}]

salary_above(records, 80000)
# ['Alice', 'Charlie', 'Eve']

department_roster(records)
# {'Engineering': ['Alice', 'Charlie'], 'Marketing': ['Bob', 'Diana'], 'Design': ['Eve']}

average_salary(records)
# 86000.0

update_salaries(records, 10)
# [{'name': 'Alice', 'department': 'Engineering', 'salary': 104500.0, ...}, ...]

build_summary(records)
# {'total': 5, 'active_count': 4, 'departments': ['Design', 'Engineering', 'Marketing'], 'highest_salary': 110000}
```

## Running the tests

```bash
cd challenges/02_data_wrangler
pytest test_challenge.py -v
```

All 20 tests should pass when you are done.
