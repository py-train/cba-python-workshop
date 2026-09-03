"""Challenge 03 — Log Line Analysis.

Implement the six functions below. Do not change the function signatures.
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

# ── Sample data (same log lines used in the tests) ───────────────────────
# Each line follows the format:  TIMESTAMP | LEVEL | SERVICE | message text

SAMPLE_LOGS = [
    "2026-08-28 08:00:12 | ERROR | auth-service | Failed login for user admin",
    "2026-08-28 08:01:45 | WARNING | payment-api | Retry attempt 3 for txn 9812",
    "2026-08-28 08:01:50 | INFO | auth-service | User admin locked after 5 attempts",
    "2026-08-28 08:02:10 | ERROR | payment-api | Transaction 9812 timed out",
    "2026-08-28 08:03:00 | INFO | scheduler | Daily cleanup job started",
]

# Some lines may be malformed (missing separators, empty, etc.):
MESSY_LOGS = [
    "2026-08-28 08:00:12 | ERROR | auth-service | Failed login for user admin",
    "this line is totally broken",
    "",
    "2026-08-28 08:03:00 | INFO | scheduler | Daily cleanup job started",
    "only | two | parts",
]


# ── Functions to implement ────────────────────────────────────────────────

def parse_log_line(line: str) -> dict | None:
    """Parse a single log line into a dictionary.

    Expected format:  TIMESTAMP | LEVEL | SERVICE | message text

    Returns a dict with keys: "timestamp", "level", "service", "message".
    Strip whitespace from each value.
    Returns None if the line does not have exactly three '|' separators.

    Example:
        parse_log_line("2026-08-28 08:00:12 | ERROR | auth-service | Failed login for user admin")
        → {'timestamp': '2026-08-28 08:00:12', 'level': 'ERROR',
           'service': 'auth-service', 'message': 'Failed login for user admin'}

        parse_log_line("no pipes here")
        → None
    """
    pass


def count_by_level(logs: list[str]) -> dict[str, int]:
    """Count log lines grouped by level. Skip malformed lines.

    Example:
        count_by_level(SAMPLE_LOGS)
        → {'ERROR': 2, 'WARNING': 1, 'INFO': 2}

        count_by_level(MESSY_LOGS)
        → {'ERROR': 1, 'INFO': 1}
    """
    pass


def get_services(logs: list[str]) -> list[str]:
    """Return a sorted list of unique service names.

    Example:
        get_services(SAMPLE_LOGS)
        → ['auth-service', 'payment-api', 'scheduler']
    """
    pass


def filter_by_level(logs: list[str], level: str) -> list[dict]:
    """Return parsed dicts for lines matching the given level.
    The comparison should be case-insensitive.

    Example:
        filter_by_level(SAMPLE_LOGS, "error")
        → [{'timestamp': '2026-08-28 08:00:12', 'level': 'ERROR',
            'service': 'auth-service', 'message': 'Failed login for user admin'},
           {'timestamp': '2026-08-28 08:02:10', 'level': 'ERROR',
            'service': 'payment-api', 'message': 'Transaction 9812 timed out'}]

        filter_by_level(SAMPLE_LOGS, "DEBUG")
        → []
    """
    pass


def most_active_service(logs: list[str]) -> str:
    """Return the service with the most log lines.
    If tied, return any one of the tied services.
    Return '' (empty string) if no valid lines.

    Example:
        most_active_service(SAMPLE_LOGS)
        → 'auth-service'  (or 'payment-api' — both appear twice)

        most_active_service([])
        → ''
    """
    pass


def error_summary(logs: list[str]) -> dict[str, list[str]]:
    """Map each service to its list of ERROR messages (just the message part).
    Only include services that have at least one ERROR.
    Preserve the order in which messages appear.

    Example:
        error_summary(SAMPLE_LOGS)
        → {'auth-service': ['Failed login for user admin'],
           'payment-api': ['Transaction 9812 timed out']}

        error_summary(["2026-08-28 08:00:00 | INFO | svc | all good"])
        → {}
    """
    pass


# ── Quick manual check (run: python challenge.py) ────────────────────────

if __name__ == "__main__":
    print("parse_log_line   →", parse_log_line(SAMPLE_LOGS[0]))
    print("count_by_level   →", count_by_level(SAMPLE_LOGS))
    print("get_services     →", get_services(SAMPLE_LOGS))
    print("filter_by_level  →", filter_by_level(SAMPLE_LOGS, "error"))
    print("most_active_svc  →", most_active_service(SAMPLE_LOGS))
    print("error_summary    →", error_summary(SAMPLE_LOGS))
