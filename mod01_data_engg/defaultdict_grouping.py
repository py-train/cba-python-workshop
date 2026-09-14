"""
defaultdict grouping — warm up before grouping incidents by severity/service.

defaultdict(list) lets you append to a key without checking if it exists first.
Great for bucketing items by category without KeyError.
"""
from collections import defaultdict


def group_by_category(items: list[dict], key: str) -> dict:
    # TODO: group items by items[key], returning a dict of lists
    # Hint: defaultdict(list) then .append() in a loop
    pass


if __name__ == "__main__":
    events = [
        {"name": "login",    "user": "alice"},
        {"name": "logout",   "user": "bob"},
        {"name": "login",    "user": "charlie"},
        {"name": "purchase", "user": "alice"},
        {"name": "logout",   "user": "alice"},
    ]
    grouped = group_by_category(events, "name")
    for event_type, ev_list in grouped.items():
        print(f"{event_type}: {[e['user'] for e in ev_list]}")
    # Expected:
    # login:    ['alice', 'charlie']
    # logout:   ['bob', 'alice']
    # purchase: ['alice']
