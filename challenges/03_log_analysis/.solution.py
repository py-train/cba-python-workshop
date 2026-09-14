"""Reference solution — not distributed to participants."""

from collections import Counter, defaultdict


def parse_log_line(line: str) -> dict | None:
    parts = line.split("|", maxsplit=3)
    if len(parts) != 4:
        return None
    return {
        "timestamp": parts[0].strip(),
        "level": parts[1].strip(),
        "service": parts[2].strip(),
        "message": parts[3].strip(),
    }


def count_by_level(logs: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for line in logs:
        parsed = parse_log_line(line)
        if parsed:
            level = parsed["level"]
            counts[level] = counts.get(level, 0) + 1
    return counts


def get_services(logs: list[str]) -> list[str]:
    services = set()
    for line in logs:
        parsed = parse_log_line(line)
        if parsed:
            services.add(parsed["service"])
    return sorted(services)


def filter_by_level(logs: list[str], level: str) -> list[dict]:
    results = []
    for line in logs:
        parsed = parse_log_line(line)
        if parsed and parsed["level"].upper() == level.upper():
            results.append(parsed)
    return results


def most_active_service(logs: list[str]) -> str:
    counts: Counter = Counter()
    for line in logs:
        parsed = parse_log_line(line)
        if parsed:
            counts[parsed["service"]] += 1
    if not counts:
        return ""
    return counts.most_common(1)[0][0]


def error_summary(logs: list[str]) -> dict[str, list[str]]:
    summary: dict[str, list[str]] = defaultdict(list)
    for line in logs:
        parsed = parse_log_line(line)
        if parsed and parsed["level"] == "ERROR":
            summary[parsed["service"]].append(parsed["message"])
    return dict(summary)
