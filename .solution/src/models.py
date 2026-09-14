"""Domain models for incident data."""

import logging
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

logger = logging.getLogger(__name__)

VALID_SEVERITIES = {"critical", "high", "medium", "low"}
VALID_STATUSES = {"open", "resolved", "investigating"}


@dataclass
class Incident:
    id: str
    title: str
    severity: str
    service: str
    status: str
    description: str
    created_at: Optional[datetime] = None


def incident_from_dict(data: dict) -> Incident:
    required = {"id", "title", "severity", "service", "status", "description"}
    missing = required - data.keys()
    if missing:
        raise ValueError(f"Missing required fields: {missing}")
    if not data["id"]:
        raise ValueError("id cannot be empty")
    if data["severity"] not in VALID_SEVERITIES:
        raise ValueError(
            f"Invalid severity {data['severity']!r}. Must be one of: {VALID_SEVERITIES}"
        )
    if data["status"] not in VALID_STATUSES:
        raise ValueError(
            f"Invalid status {data['status']!r}. Must be one of: {VALID_STATUSES}"
        )

    created_at = None
    if data.get("created_at"):
        created_at = datetime.fromisoformat(data["created_at"].replace("Z", "+00:00"))

    incident = Incident(
        id=data["id"],
        title=data["title"],
        severity=data["severity"],
        service=data["service"],
        status=data["status"],
        description=data["description"],
        created_at=created_at,
    )
    logger.debug("Parsed incident %s (severity=%s)", incident.id, incident.severity)
    return incident


def incident_to_dict(incident: Incident) -> dict:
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


def to_db_dict(incident: Incident) -> dict:
    return incident_to_dict(incident)
