"""Challenge 02 — Data Wrangler.

Implement the seven functions below using only built-in Python (no imports).
Do not change the function signatures.
Run `pytest test_challenge.py -v` to check your work.

HOW TO USE THIS FILE
--------------------
1. Read each function's docstring — it describes what the function should do
   and shows an example with expected output.
2. Replace `pass` with your code.
3. You can test manually by running:  python challenge.py
   The sample data and a quick check are at the bottom of this file.
4. When ready, run the full test suite:  pytest test_challenge.py -v
"""

# ── Sample data (same records used in the tests) ─────────────────────────
# Use these to understand the shape of the input.

SAMPLE_RECORDS = [
    {"name": "Alice", "department": "Engineering", "salary": 95000, "active": True},
    {"name": "Bob", "department": "Marketing", "salary": 72000, "active": False},
    {"name": "Charlie", "department": "Engineering", "salary": 110000, "active": True},
    {"name": "Diana", "department": "Marketing", "salary": 68000, "active": True},
    {"name": "Eve", "department": "Design", "salary": 85000, "active": True},
]

# Some records may have missing keys:
MESSY_RECORDS = [
    {"name": "Alice", "department": "Engineering", "salary": 95000, "active": True},
    {"department": "Ghost", "salary": 50000, "active": False},      # missing name
    {"name": "Charlie", "salary": 80000},                           # missing department, active
    {"name": "Diana", "department": "Marketing"},                   # missing salary, active
]


# ── Functions to implement ────────────────────────────────────────────────

def get_names(records: list[dict]) -> list[str]:
    """Return a list of 'name' values. Skip records missing the key.

    Example:
        get_names(SAMPLE_RECORDS)
        → ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve']

        get_names(MESSY_RECORDS)
        → ['Alice', 'Charlie', 'Diana']
    """
    pass


def active_employees(records: list[dict]) -> list[dict]:
    """Return records where 'active' is True. Missing key means not active.

    Example:
        active_employees(SAMPLE_RECORDS)
        → [{"name": "Alice", ...}, {"name": "Charlie", ...},
           {"name": "Diana", ...}, {"name": "Eve", ...}]

        active_employees(MESSY_RECORDS)
        → [{"name": "Alice", ...}]
    """
    pass


def salary_above(records: list[dict], threshold: int) -> list[str]:
    """Return names of employees whose salary is strictly above threshold.
    Skip records missing 'name' or 'salary'.

    Example:
        salary_above(SAMPLE_RECORDS, 80000)
        → ['Alice', 'Charlie', 'Eve']

        salary_above(SAMPLE_RECORDS, 200000)
        → []
    """
    pass


def department_roster(records: list[dict]) -> dict[str, list[str]]:
    """Group names by department. Skip records missing name or department.

    Example:
        department_roster(SAMPLE_RECORDS)
        → {'Engineering': ['Alice', 'Charlie'],
           'Marketing': ['Bob', 'Diana'],
           'Design': ['Eve']}

        department_roster(MESSY_RECORDS)
        → {'Engineering': ['Alice'], 'Marketing': ['Diana']}
    """
    pass


def average_salary(records: list[dict]) -> float:
    """Return average salary across records that have a 'salary' key.
    Return 0.0 if no records have a salary.

    Example:
        average_salary(SAMPLE_RECORDS)
        → 86000.0

        average_salary([{"name": "Ghost"}])
        → 0.0
    """
    pass


def update_salaries(records: list[dict], pct: float) -> list[dict]:
    """Return a new list with salaries raised by pct percent.
    pct=10 means a 10% raise.  Do not mutate the original records.
    Records without a 'salary' key are included unchanged.

    Example:
        update_salaries(SAMPLE_RECORDS, 10)
        → [{"name": "Alice", "salary": 104500.0, ...},
           {"name": "Bob", "salary": 79200.0, ...}, ...]
    """
    pass


def build_summary(records: list[dict]) -> dict:
    """Return a summary dict with these keys:
      - "total"           → number of records
      - "active_count"    → number where 'active' is True
      - "departments"     → sorted list of unique department names
      - "highest_salary"  → highest salary value, or 0 if none

    Example:
        build_summary(SAMPLE_RECORDS)
        → {'total': 5, 'active_count': 4,
           'departments': ['Design', 'Engineering', 'Marketing'],
           'highest_salary': 110000}

        build_summary([])
        → {'total': 0, 'active_count': 0, 'departments': [], 'highest_salary': 0}
    """
    pass


# ── Quick manual check (run: python challenge.py) ────────────────────────

if __name__ == "__main__":
    print("get_names        →", get_names(SAMPLE_RECORDS))
    print("active_employees →", [r["name"] for r in (active_employees(SAMPLE_RECORDS) or [])])
    print("salary_above     →", salary_above(SAMPLE_RECORDS, 80000))
    print("department_roster→", department_roster(SAMPLE_RECORDS))
    print("average_salary   →", average_salary(SAMPLE_RECORDS))
    print("update_salaries  →", update_salaries(SAMPLE_RECORDS, 10))
    print("build_summary    →", build_summary(SAMPLE_RECORDS))
