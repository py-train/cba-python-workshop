"""Domain models for incident data.

This module is intentionally incomplete. Participants will complete it in Module 2.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


# TODO: Complete this dataclass in Module 2
# Hint: Add fields for id, title, severity, service, status, created_at, description
@dataclass
class Incident:
    """Represents a single incident record."""

    # Add your fields here
    pass


def incident_from_dict(data: dict) -> Incident:
    """Convert a dictionary to an Incident object.

    Args:
        data: Dictionary with incident fields

    Returns:
        Incident object

    Raises:
        ValueError: If required fields are missing
    """
    # TODO: Implement this function in Module 2
    # Hint: Validate required fields, convert types, return Incident
    pass


def incident_to_dict(incident: Incident) -> dict:
    """Convert an Incident object to a dictionary.

    Args:
        incident: Incident object

    Returns:
        Dictionary representation
    """
    # TODO: Implement this function in Module 2
    pass