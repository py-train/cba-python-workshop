"""Reference solution — not distributed to participants."""


def get_names(records: list[dict]) -> list[str]:
    result = []
    for r in records:
        if "name" in r:
            result.append(r["name"])
    return result


def active_employees(records: list[dict]) -> list[dict]:
    result = []
    for r in records:
        if r.get("active") is True:
            result.append(r)
    return result


def salary_above(records: list[dict], threshold: int) -> list[str]:
    result = []
    for r in records:
        if "name" in r and "salary" in r and r["salary"] > threshold:
            result.append(r["name"])
    return result


def department_roster(records: list[dict]) -> dict[str, list[str]]:
    roster = {}
    for r in records:
        if "name" in r and "department" in r:
            dept = r["department"]
            if dept not in roster:
                roster[dept] = []
            roster[dept].append(r["name"])
    return roster


def average_salary(records: list[dict]) -> float:
    total = 0
    count = 0
    for r in records:
        if "salary" in r:
            total += r["salary"]
            count += 1
    if count == 0:
        return 0.0
    return total / count


def update_salaries(records: list[dict], pct: float) -> list[dict]:
    updated = []
    for r in records:
        new_record = {}
        for key in r:
            new_record[key] = r[key]
        if "salary" in new_record:
            new_record["salary"] = new_record["salary"] * (1 + pct / 100)
        updated.append(new_record)
    return updated


def build_summary(records: list[dict]) -> dict:
    total = len(records)
    active_count = 0
    departments = set()
    highest_salary = 0

    for r in records:
        if r.get("active") is True:
            active_count += 1
        if "department" in r:
            departments.add(r["department"])
        if "salary" in r and r["salary"] > highest_salary:
            highest_salary = r["salary"]

    return {
        "total": total,
        "active_count": active_count,
        "departments": sorted(departments),
        "highest_salary": highest_salary,
    }
