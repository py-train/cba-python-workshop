"""Domain models for incident data.

This module is intentionally incomplete. Participants will complete it in Module 2.
"""

import logging
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

logger = logging.getLogger(__name__)


# TODO: Complete this dataclass in Module 2
# Add fields: id (str), title (str), severity (str), service (str),
#             status (str), description (str), created_at (Optional[datetime] = None)
@dataclass
class Incident:
    """Represents a single incident record."""
    pass


def incident_from_dict(data: dict) -> "Incident":
    """Convert a dictionary to an Incident object.

    Args:
        data: Dictionary with incident fields

    Returns:
        Incident object

    Raises:
        ValueError: If required fields are missing or values are invalid

    Validation pattern (add in Module 3):
        required = {"id", "title", "severity", "service", "status", "description"}
        missing = required - data.keys()
        if missing:
            raise ValueError(f"Missing required fields: {missing}")
        # Add more field-level validation here (e.g. severity must be in VALID_SEVERITIES)
    """
    # TODO: Implement in Module 2
    # Hint: validate required fields, parse created_at string to datetime, return Incident(...)
    pass


def incident_to_dict(incident: "Incident") -> dict:
    """Convert an Incident object to a dictionary.

    Args:
        incident: Incident object

    Returns:
        Dictionary representation
    """
    logger.debug("Converting incident %s to dict", incident.id)
    return {
        "id": incident.id,
        "title": incident.title,
        "severity": incident.severity,
        "service": incident.service,
        "status": incident.status,
        "description": incident.description,
        "created_at": incident.created_at.isoformat() if incident.created_at else None,
    }


def to_db_dict(incident: "Incident") -> dict:
    """Serialize an Incident to a plain dict for DuckDB storage.

    Args:
        incident: Incident object

    Returns:
        Dict with all fields; created_at as an ISO string
    """
    # TODO: Implement in Module 4
    # Hint: reuse or adapt incident_to_dict — created_at should be a string
    pass
