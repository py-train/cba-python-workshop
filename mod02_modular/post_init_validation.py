"""
__post_init__ validation — warm up before validating Incident fields.

@dataclass calls __post_init__ after __init__. Use it to enforce invariants
and raise ValueError for bad data rather than silently accepting garbage.
"""
from dataclasses import dataclass


VALID_PRIORITIES = {"low", "medium", "high", "critical"}


@dataclass
class Task:
    title: str
    priority: str
    assignee: str

    def __post_init__(self):
        # TODO: raise ValueError if priority is not in VALID_PRIORITIES
        # TODO: raise ValueError if title is an empty string
        pass


if __name__ == "__main__":
    t = Task(title="Fix login bug", priority="high", assignee="alice")
    print(t)
    # Expected: Task(title='Fix login bug', priority='high', assignee='alice')

    try:
        bad = Task(title="Deploy", priority="urgent", assignee="bob")
    except ValueError as e:
        print(f"Caught: {e}")
    # Expected: Caught: Invalid priority 'urgent'. Must be one of: ...

    try:
        empty_title = Task(title="", priority="low", assignee="carol")
    except ValueError as e:
        print(f"Caught: {e}")
    # Expected: Caught: title cannot be empty
