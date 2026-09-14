"""
Type hints — warm up before annotating the Incident model and analysis functions.

Type hints don't change runtime behavior but enable mypy static analysis
and IDE autocompletion. Run: mypy type_hints.py to see feedback.
"""
from typing import Optional


# TODO: Add type hints to all parameters and return values in the three functions below.
# Then run: mypy type_hints.py
# Without hints: mypy says "Success: no issues found" (it can't check unannotated code)
# With hints:    mypy validates call sites and catches type mismatches


def greet(name):
    return f"Hello, {name}!"


def find_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return None


def summarize_scores(scores):
    if not scores:
        return None
    return {"min": min(scores), "max": max(scores), "avg": sum(scores) / len(scores)}


if __name__ == "__main__":
    print(greet("Alice"))

    users = [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]
    print(find_user(users, 1))
    print(find_user(users, 99))

    print(summarize_scores([85, 92, 78, 95]))
    print(summarize_scores([]))
