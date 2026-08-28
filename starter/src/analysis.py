"""Incident analysis and reporting utilities.

This module contains functions for analyzing incident data.
"""

from typing import List, Dict, Any
from collections import Counter


def count_by_severity(incidents: List[Dict[str, Any]]) -> Dict[str, int]:
    """Count incidents grouped by severity level.

    Args:
        incidents: List of incident dictionaries

    Returns:
        Dictionary mapping severity to count
    """
    # TODO: Implement in Module 1
    # Hint: Use Counter or a dictionary comprehension
    pass


def count_by_service(incidents: List[Dict[str, Any]]) -> Dict[str, int]:
    """Count incidents grouped by service.

    Args:
        incidents: List of incident dictionaries

    Returns:
        Dictionary mapping service to count
    """
    # TODO: Implement in Module 1
    pass


def filter_by_severity(
    incidents: List[Dict[str, Any]], 
    severity: str
) -> List[Dict[str, Any]]:
    """Filter incidents by severity level.

    Args:
        incidents: List of incident dictionaries
        severity: Severity level to filter by

    Returns:
        Filtered list of incidents
    """
    # TODO: Implement in Module 1
    # Hint: Use a list comprehension
    pass


def get_high_priority_incidents(
    incidents: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """Get incidents that are high priority (critical or high severity, open status).

    Args:
        incidents: List of incident dictionaries

    Returns:
        List of high priority incidents
    """
    # TODO: Implement in Module 1
    # Hint: Filter by severity and status
    pass


def generate_summary_report(incidents: List[Dict[str, Any]]) -> str:
    """Generate a human-readable summary report.

    Args:
        incidents: List of incident dictionaries

    Returns:
        Formatted summary string
    """
    # TODO: Implement in Module 1
    # Hint: Use f-strings and include counts by severity and service
    pass