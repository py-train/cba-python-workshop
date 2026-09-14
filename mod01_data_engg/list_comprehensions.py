"""
List comprehensions — warm up before filtering and transforming incidents.

Pattern: [expression for item in iterable if condition]
Replaces a for-loop + append with a single readable expression.
"""


def filter_above_threshold(numbers: list[int], threshold: int) -> list[int]:
    # TODO: return only numbers greater than threshold, using a list comprehension
    pass


def extract_field(records: list[dict], field: str) -> list:
    # TODO: extract a single field from each record, using a list comprehension
    pass


def filter_and_transform(records: list[dict], key: str, value: str, transform_key: str) -> list:
    # TODO: filter records where record[key] == value, then extract transform_key — one comprehension
    pass


if __name__ == "__main__":
    numbers = [3, 7, 1, 9, 4, 12, 5, 8]
    print("Above 5:", filter_above_threshold(numbers, 5))
    # Expected: [7, 9, 12, 8]

    logs = [
        {"level": "ERROR", "msg": "disk full"},
        {"level": "INFO",  "msg": "started"},
        {"level": "ERROR", "msg": "timeout"},
        {"level": "WARN",  "msg": "slow query"},
    ]
    print("All levels:    ", extract_field(logs, "level"))
    # Expected: ['ERROR', 'INFO', 'ERROR', 'WARN']

    print("Error messages:", filter_and_transform(logs, "level", "ERROR", "msg"))
    # Expected: ['disk full', 'timeout']
