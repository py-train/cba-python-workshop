"""Incident analysis and reporting utilities.

This module contains functions for analyzing incident data.
"""

import logging
from typing import List, Dict, Any
from collections import Counter

logger = logging.getLogger(__name__)


def count_by_severity(incidents: List[Dict[str, Any]]) -> Dict[str, int]:
    """Count incidents grouped by severity level.

    Args:
        incidents: List of incident dictionaries

    Returns:
        Dictionary mapping severity to count
    """
    # TODO: Implement in Module 1
    # Hint: Counter(i["severity"] for i in incidents) then dict(...)
    pass


def count_by_service(incidents: List[Dict[str, Any]]) -> Dict[str, int]:
    """Count incidents grouped by service.

    Args:
        incidents: List of incident dictionaries

    Returns:
        Dictionary mapping service to count
    """
    # TODO: Implement in Module 1
    # Hint: same pattern as count_by_severity
    pass


def filter_by_severity(
    incidents: List[Dict[str, Any]],
    severity: str,
) -> List[Dict[str, Any]]:
    """Filter incidents by severity level.

    Args:
        incidents: List of incident dictionaries
        severity: Severity level to filter by

    Returns:
        Filtered list of incidents
    """
    # TODO: Implement in Module 1
    # Hint: [i for i in incidents if i["severity"] == severity]
    pass


def get_high_priority_incidents(
    incidents: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """Get incidents that are high priority (critical or high severity, open status).

    Args:
        incidents: List of incident dictionaries

    Returns:
        List of high priority incidents
    """
    # TODO: Implement in Module 1
    # Hint: severity in {"critical", "high"} AND status == "open"
    pass


def generate_summary_report(incidents: List[Dict[str, Any]]) -> str:
    """Generate a human-readable summary report.

    This function calls the four functions above — implement those first.

    Args:
        incidents: List of incident dictionaries

    Returns:
        Formatted summary string
    """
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
