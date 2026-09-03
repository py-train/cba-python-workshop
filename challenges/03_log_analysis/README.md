# Challenge 03: Log Line Analysis

You have been handed a list of server log lines. Each line follows this format:

```
TIMESTAMP | LEVEL | SERVICE | message text
```

For example:

```
2026-08-28 08:00:12 | ERROR | auth-service | Failed login for user admin
2026-08-28 08:01:45 | WARNING | payment-api | Retry attempt 3 for txn 9812
2026-08-28 08:01:50 | INFO | auth-service | User admin locked after 5 attempts
2026-08-28 08:02:10 | ERROR | payment-api | Transaction 9812 timed out
2026-08-28 08:03:00 | INFO | scheduler | Daily cleanup job started
```

Your task is to implement **six functions** that parse and summarise these logs.

---

## Functions to implement

### 1. `parse_log_line(line: str) -> dict`

Parse a single log line and return a dictionary with keys
`"timestamp"`, `"level"`, `"service"`, and `"message"`.

Strip whitespace from each value.

If the line does not contain exactly three `|` separators, return `None`.

### 2. `count_by_level(logs: list[str]) -> dict[str, int]`

Return a dictionary mapping each log level to the number of times it appears.

Skip malformed lines.

### 3. `get_services(logs: list[str]) -> list[str]`

Return a **sorted** list of unique service names found in the logs.

### 4. `filter_by_level(logs: list[str], level: str) -> list[dict]`

Return a list of parsed dictionaries for lines matching the given level.

The comparison should be **case-insensitive**.

### 5. `most_active_service(logs: list[str]) -> str`

Return the service name that appears in the most log lines.

If there is a tie, return any one of the tied services.

Return `""` for an empty or fully-malformed list.

### 6. `error_summary(logs: list[str]) -> dict[str, list[str]]`

Return a dictionary mapping each service to a list of its **ERROR** messages
(just the message part, not the full line).

Only include services that have at least one ERROR. Preserve the order in
which messages appear.

---

## Examples

```python
logs = [
    "2026-08-28 08:00:12 | ERROR | auth-service | Failed login for user admin",
    "2026-08-28 08:01:45 | WARNING | payment-api | Retry attempt 3 for txn 9812",
    "2026-08-28 08:01:50 | INFO | auth-service | User admin locked after 5 attempts",
    "2026-08-28 08:02:10 | ERROR | payment-api | Transaction 9812 timed out",
    "2026-08-28 08:03:00 | INFO | scheduler | Daily cleanup job started",
]

parse_log_line(logs[0])
# {'timestamp': '2026-08-28 08:00:12', 'level': 'ERROR',
#  'service': 'auth-service', 'message': 'Failed login for user admin'}

count_by_level(logs)
# {'ERROR': 2, 'WARNING': 1, 'INFO': 2}

get_services(logs)
# ['auth-service', 'payment-api', 'scheduler']

filter_by_level(logs, "error")
# [{'timestamp': '2026-08-28 08:00:12', 'level': 'ERROR',
#   'service': 'auth-service', 'message': 'Failed login for user admin'},
#  {'timestamp': '2026-08-28 08:02:10', 'level': 'ERROR',
#   'service': 'payment-api', 'message': 'Transaction 9812 timed out'}]

most_active_service(logs)
# 'auth-service'  (appears 2 times, tied with payment-api; either is acceptable)

error_summary(logs)
# {'auth-service': ['Failed login for user admin'],
#  'payment-api': ['Transaction 9812 timed out']}
```

## Running the tests

```bash
cd challenges/03_log_analysis
pytest test_challenge.py -v
```

All 17 tests should pass when you are done.
