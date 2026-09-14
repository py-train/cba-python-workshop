"""
analyzer.py — the original monolithic incident analyzer.

This is what "just write a script" looks like. It works fine for a single use case.
But ask yourself what happens when requirements grow:

  - How would you test just the severity counting?
    You can't — the logic is buried inside run(), tangled with I/O.

  - How would you add CSV support?
    You'd duplicate the entire file-reading block inside run().

  - How would you expose this as an API?
    The analysis output is glued to print statements — you'd need to refactor everything.

  - How would you reuse the summary logic from a CLI command with --source db?
    You'd copy-paste it.

Compare this to starter/src/ where each concern is a separate, testable function:
  parser.py    — reads files; independently testable, reusable
  analysis.py  — pure functions; no I/O, easy to test and compose
  models.py    — typed domain object; validates and serialises cleanly
  cli.py       — thin command handler; wires args → functions → output
  api.py       — thin HTTP layer; calls the same functions as the CLI
  db.py        — persistence; composable with analysis functions
"""

import json
import sys
from pathlib import Path
from collections import Counter


VALID_SEVERITIES = ("critical", "high", "medium", "low")


def run(file_path: str | Path) -> None:
    # ---- Read ---------------------------------------------------------------
    path = Path(file_path)
    if not path.exists():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        sys.exit(1)

    with open(path) as f:
        records = json.load(f)

    # ---- Parse + validate (inline) ------------------------------------------
    incidents = []
    for record in records:
        if not isinstance(record, dict):
            print("WARNING: skipping non-dict record", file=sys.stderr)
            continue
        missing = {"id", "severity", "service", "status", "title"} - record.keys()
        if missing:
            print(f"WARNING: skipping {record.get('id', '?')} — missing {missing}", file=sys.stderr)
            continue
        if record["severity"] not in VALID_SEVERITIES:
            print(f"WARNING: unknown severity '{record['severity']}' in {record['id']}", file=sys.stderr)
        incidents.append(record)

    # ---- Analyze (inline, mixed with the loop above) ------------------------
    total = len(incidents)
    severities: Counter = Counter()
    services: Counter = Counter()
    high_priority = []

    for inc in incidents:
        severities[inc["severity"]] += 1
        services[inc["service"]] += 1
        if inc.get("severity") in ("critical", "high") and inc.get("status") == "open":
            high_priority.append(inc)

    # ---- Report (inline, mixed with analysis logic) -------------------------
    print("=" * 40)
    print("Incident Summary Report")
    print("=" * 40)
    print(f"Total: {total}")
    print("\nBy severity:")
    for sev, count in sorted(severities.items()):
        print(f"  {sev}: {count}")
    print("\nBy service:")
    for svc, count in sorted(services.items()):
        print(f"  {svc}: {count}")
    print(f"\nHigh priority (open, critical/high): {len(high_priority)}")
    for inc in high_priority:
        print(f"  [{inc['severity'].upper()}] {inc['id']}: {inc['title']}")


# Want to add a --severity filter flag? You'd add it to run() and parse sys.argv here.
# Want CSV output mode? You'd add an if/else block inside run().
# Want to call this from a web endpoint? You'd need to capture stdout somehow.
# Want to test that "critical + resolved" is excluded? You'd run the whole script.
#
# The modular version in starter/src/ avoids all of this by separating concerns.

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} <path-to-incidents.json>")
        sys.exit(1)
    run(sys.argv[1])
