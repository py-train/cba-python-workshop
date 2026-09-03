"""Tests for Challenge 02 — Data Wrangler.

Do not modify this file. All 20 tests should pass when challenge.py is complete.
"""

import pytest
from challenge import (
    get_names,
    active_employees,
    salary_above,
    department_roster,
    average_salary,
    update_salaries,
    build_summary,
)


# ── fixtures ──────────────────────────────────────────────────────────────

@pytest.fixture
def team():
    return [
        {"name": "Alice", "department": "Engineering", "salary": 95000, "active": True},
        {"name": "Bob", "department": "Marketing", "salary": 72000, "active": False},
        {"name": "Charlie", "department": "Engineering", "salary": 110000, "active": True},
        {"name": "Diana", "department": "Marketing", "salary": 68000, "active": True},
        {"name": "Eve", "department": "Design", "salary": 85000, "active": True},
    ]


@pytest.fixture
def messy_records():
    return [
        {"name": "Alice", "department": "Engineering", "salary": 95000, "active": True},
        {"department": "Ghost", "salary": 50000, "active": False},      # missing name
        {"name": "Charlie", "salary": 80000},                           # missing department, active
        {"name": "Diana", "department": "Marketing"},                   # missing salary, active
    ]


# ── get_names ─────────────────────────────────────────────────────────────

class TestGetNames:
    def test_all_present(self, team):
        assert get_names(team) == ["Alice", "Bob", "Charlie", "Diana", "Eve"]

    def test_skips_missing_name(self, messy_records):
        assert get_names(messy_records) == ["Alice", "Charlie", "Diana"]

    def test_empty(self):
        assert get_names([]) == []


# ── active_employees ──────────────────────────────────────────────────────

class TestActiveEmployees:
    def test_filters_active(self, team):
        result = active_employees(team)
        names = [r["name"] for r in result]
        assert names == ["Alice", "Charlie", "Diana", "Eve"]

    def test_missing_key_treated_inactive(self, messy_records):
        result = active_employees(messy_records)
        assert len(result) == 1
        assert result[0]["name"] == "Alice"

    def test_empty(self):
        assert active_employees([]) == []


# ── salary_above ──────────────────────────────────────────────────────────

class TestSalaryAbove:
    def test_threshold(self, team):
        assert salary_above(team, 80000) == ["Alice", "Charlie", "Eve"]

    def test_no_matches(self, team):
        assert salary_above(team, 200000) == []

    def test_skips_missing_fields(self, messy_records):
        result = salary_above(messy_records, 90000)
        assert result == ["Alice"]


# ── department_roster ─────────────────────────────────────────────────────

class TestDepartmentRoster:
    def test_grouping(self, team):
        roster = department_roster(team)
        assert roster == {
            "Engineering": ["Alice", "Charlie"],
            "Marketing": ["Bob", "Diana"],
            "Design": ["Eve"],
        }

    def test_skips_incomplete(self, messy_records):
        roster = department_roster(messy_records)
        assert roster == {"Engineering": ["Alice"], "Marketing": ["Diana"]}

    def test_empty(self):
        assert department_roster([]) == {}


# ── average_salary ────────────────────────────────────────────────────────

class TestAverageSalary:
    def test_average(self, team):
        assert average_salary(team) == pytest.approx(86000.0)

    def test_no_salaries(self):
        records = [{"name": "Ghost"}]
        assert average_salary(records) == 0.0

    def test_empty(self):
        assert average_salary([]) == 0.0


# ── update_salaries ──────────────────────────────────────────────────────

class TestUpdateSalaries:
    def test_raises_salaries(self, team):
        updated = update_salaries(team, 10)
        assert updated[0]["salary"] == pytest.approx(104500.0)
        assert updated[1]["salary"] == pytest.approx(79200.0)

    def test_does_not_mutate_original(self, team):
        original_salary = team[0]["salary"]
        update_salaries(team, 50)
        assert team[0]["salary"] == original_salary

    def test_records_without_salary_unchanged(self, messy_records):
        updated = update_salaries(messy_records, 20)
        assert "salary" not in updated[3] or updated[3].get("salary") is None or updated[3] == {
            "name": "Diana", "department": "Marketing"
        }


# ── build_summary ─────────────────────────────────────────────────────────

class TestBuildSummary:
    def test_full_summary(self, team):
        s = build_summary(team)
        assert s["total"] == 5
        assert s["active_count"] == 4
        assert s["departments"] == ["Design", "Engineering", "Marketing"]
        assert s["highest_salary"] == 110000

    def test_empty(self):
        s = build_summary([])
        assert s == {
            "total": 0,
            "active_count": 0,
            "departments": [],
            "highest_salary": 0,
        }
