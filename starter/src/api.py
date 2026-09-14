"""FastAPI application for the Incident Analyzer.

This module is intentionally incomplete. Participants will complete it in Module 4.
"""

import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path
from typing import Optional

from . import db, analysis, parser
from .models import incident_from_dict
from .db import DEFAULT_DB_PATH

logger = logging.getLogger(__name__)

app = FastAPI(title="Incident Analyzer API", version="0.1.0")


# ---- Pydantic schemas (request / response bodies) ----

class IncidentIn(BaseModel):
    id: str
    title: str
    severity: str
    service: str
    status: str
    description: str
    created_at: Optional[str] = None


class IncidentUpdate(BaseModel):
    title: Optional[str] = None
    severity: Optional[str] = None
    service: Optional[str] = None
    status: Optional[str] = None
    description: Optional[str] = None


class BulkIngestRequest(BaseModel):
    file_path: str


# ---- Helper ----

def _conn():
    return db.init_db(DEFAULT_DB_PATH)


# ---- Pre-implemented endpoints (study these as patterns for the TODO endpoints below) ----

@app.post("/incidents", status_code=201)
def create_incident(incident: IncidentIn):
    """Ingest a single incident."""
    obj = incident_from_dict(incident.model_dump())
    conn = _conn()
    db.insert_incident(conn, obj)
    logger.info("Created incident %s via API", incident.id)
    return db.get_incident_by_id(conn, incident.id)


@app.post("/incidents/bulk", status_code=201)
def bulk_create_incidents(request: BulkIngestRequest):
    """Ingest incidents from a file path. Body: {"file_path": "/path/to/file.json"}"""
    records = parser.load_incidents(Path(request.file_path))
    incidents = [incident_from_dict(r) for r in records]
    conn = _conn()
    count = db.bulk_insert_incidents(conn, incidents)
    logger.info("Bulk inserted %d incidents from %s", count, request.file_path)
    return {"inserted": count}


# NOTE: /incidents/summary must be defined BEFORE /incidents/{incident_id}
# so FastAPI matches the literal "summary" path before the dynamic segment.
@app.get("/incidents/summary")
def get_summary():
    """Return a text summary using analysis.generate_summary_report."""
    conn = _conn()
    incidents = db.get_all_incidents(conn)
    summary = analysis.generate_summary_report(incidents)
    logger.info("Generated API summary")
    return {"summary": summary}


@app.put("/incidents/{incident_id}")
def update_incident_endpoint(incident_id: str, updates: IncidentUpdate):
    """Update an existing incident."""
    conn = _conn()
    updated = db.update_incident(conn, incident_id, updates.model_dump(exclude_none=True))
    if not updated:
        raise HTTPException(status_code=404, detail=f"Incident {incident_id} not found")
    logger.info("Updated incident %s via API", incident_id)
    return updated


# ---- TODO endpoints ----

@app.get("/incidents")
def list_incidents(severity: Optional[str] = None, service: Optional[str] = None):
    """List all incidents, optionally filtered by severity or service.

    TODO: Implement in Module 4
    Hint: db.filter_incidents(conn, severity=severity, service=service)
    """
    # TODO: Implement in Module 4
    pass


@app.get("/incidents/{incident_id}")
def get_incident(incident_id: str):
    """Fetch a single incident by ID.

    TODO: Implement in Module 4
    Hint: db.get_incident_by_id(conn, incident_id)
          raise HTTPException(status_code=404, ...) if the result is None
    """
    # TODO: Implement in Module 4
    pass


@app.delete("/incidents/{incident_id}", status_code=204)
def delete_incident_endpoint(incident_id: str):
    """Delete an incident by ID.

    TODO: Implement in Module 4
    Hint: db.delete_incident(conn, incident_id) returns True/False
          raise HTTPException(404) if False
    """
    # TODO: Implement in Module 4
    pass
