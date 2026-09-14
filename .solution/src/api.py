"""FastAPI application for the Incident Analyzer."""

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


def _conn():
    return db.init_db(DEFAULT_DB_PATH)


@app.post("/incidents", status_code=201)
def create_incident(incident: IncidentIn):
    obj = incident_from_dict(incident.model_dump())
    conn = _conn()
    db.insert_incident(conn, obj)
    logger.info("Created incident %s via API", incident.id)
    return db.get_incident_by_id(conn, incident.id)


@app.post("/incidents/bulk", status_code=201)
def bulk_create_incidents(request: BulkIngestRequest):
    records = parser.load_incidents(Path(request.file_path))
    incidents, errors = [], []
    for record in records:
        try:
            incidents.append(incident_from_dict(record))
        except ValueError as e:
            errors.append({"id": record.get("id"), "error": str(e)})
    conn = _conn()
    count = db.bulk_insert_incidents(conn, incidents)
    logger.info("Bulk ingested %d incidents, %d skipped, from %s", count, len(errors), request.file_path)
    return {"inserted": count, "skipped": errors}


# NOTE: /incidents/summary must be defined BEFORE /incidents/{incident_id}
# so FastAPI matches the literal "summary" path before the dynamic segment.
@app.get("/incidents/summary")
def get_summary():
    conn = _conn()
    incidents = db.get_all_incidents(conn)
    summary = analysis.generate_summary_report(incidents)
    logger.info("Served summary (%d incidents)", len(incidents))
    return {"summary": summary}


@app.get("/incidents")
def list_incidents(severity: Optional[str] = None, service: Optional[str] = None):
    conn = _conn()
    results = db.filter_incidents(conn, severity=severity, service=service)
    logger.debug("list_incidents: returning %d results", len(results))
    return results


@app.get("/incidents/{incident_id}")
def get_incident(incident_id: str):
    conn = _conn()
    incident = db.get_incident_by_id(conn, incident_id)
    if not incident:
        raise HTTPException(status_code=404, detail=f"Incident {incident_id} not found")
    return incident


@app.put("/incidents/{incident_id}")
def update_incident_endpoint(incident_id: str, updates: IncidentUpdate):
    conn = _conn()
    updated = db.update_incident(conn, incident_id, updates.model_dump(exclude_none=True))
    if not updated:
        raise HTTPException(status_code=404, detail=f"Incident {incident_id} not found")
    logger.info("Updated incident %s via API", incident_id)
    return updated


@app.delete("/incidents/{incident_id}", status_code=204)
def delete_incident_endpoint(incident_id: str):
    conn = _conn()
    if not db.delete_incident(conn, incident_id):
        raise HTTPException(status_code=404, detail=f"Incident {incident_id} not found")
    logger.info("Deleted incident %s via API", incident_id)
