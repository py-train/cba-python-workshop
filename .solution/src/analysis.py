"""Incident analysis and reporting utilities."""

import logging
from typing import List, Dict, Any
from collections import Counter

logger = logging.getLogger(__name__)


def count_by_severity(incidents: List[Dict[str, Any]]) -> Dict[str, int]:
    return dict(Counter(i["severity"] for i in incidents))


def count_by_service(incidents: List[Dict[str, Any]]) -> Dict[str, int]:
    return dict(Counter(i["service"] for i in incidents))


def filter_by_severity(
    incidents: List[Dict[str, Any]],
    severity: str,
) -> List[Dict[str, Any]]:
    return [i for i in incidents if i["severity"] == severity]


def get_high_priority_incidents(
    incidents: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    return [
        i for i in incidents
        if i["severity"] in {"critical", "high"} and i["status"] == "open"
    ]


def generate_summary_report(incidents: List[Dict[str, Any]]) -> str:
    if not incidents:
        logger.warning("generate_summary_report called with empty list")
        return "No incidents to report."

    total = len(incidents)
    by_severity = count_by_severity(incidents)
    by_service = count_by_service(incidents)
    high_priority = get_high_priority_incidents(incidents)

    logger.info("Generated summary report for %d incidents", total)

    lines = [
        f"Total incidents: {total}",
        "",
        "By severity:",
        *[f"  {k}: {v}" for k, v in sorted(by_severity.items())],
        "",
        "By service:",
        *[f"  {k}: {v}" for k, v in sorted(by_service.items())],
        "",
        f"High priority (open, critical/high): {len(high_priority)}",
    ]
    return "\n".join(lines)
