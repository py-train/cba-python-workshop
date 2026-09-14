"""DuckDB persistence layer for incident data.

This module is intentionally incomplete. Participants will complete it in Module 4.
"""

import logging
import duckdb
from pathlib import Path
from typing import Optional

from .models import Incident

logger = logging.getLogger(__name__)

DEFAULT_DB_PATH = Path("incidents.duckdb")

_CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS incidents (
    id          VARCHAR PRIMARY KEY,
    title       VARCHAR NOT NULL,
    severity    VARCHAR NOT NULL,
    service     VARCHAR NOT NULL,
    status      VARCHAR NOT NULL,
    created_at  VARCHAR,
    description VARCHAR
)
"""

_ALLOWED_UPDATE_FIELDS = {"title", "severity", "service", "status", "description", "created_at"}


# ---- Helper functions (pre-implemented — use these in your TODO functions below) ----

def _fetch_dicts(conn: duckdb.DuckDBPyConnection, sql: str, params: list | None = None) -> list[dict]:
    """Execute a SELECT and return all rows as a list of dicts."""
    conn.execute(sql, params or [])
    cols = [d[0] for d in conn.description]
    return [dict(zip(cols, row)) for row in conn.fetchall()]


def _fetch_one(conn: duckdb.DuckDBPyConnection, sql: str, params: list | None = None) -> Optional[dict]:
    """Execute a SELECT and return the first row as a dict, or None."""
    conn.execute(sql, params or [])
    cols = [d[0] for d in conn.description]
    row = conn.fetchone()
    return dict(zip(cols, row)) if row else None


# ---- Pre-implemented functions ----

def init_db(db_path: Path = DEFAULT_DB_PATH) -> duckdb.DuckDBPyConnection:
    """Open (or create) the DuckDB database and ensure the incidents table exists."""
    conn = duckdb.connect(str(db_path))
    create_incidents_table(conn)
    logger.info("Initialized database at %s", db_path)
    return conn


def create_incidents_table(conn: duckdb.DuckDBPyConnection) -> None:
    """Create the incidents table if it does not already exist."""
    conn.execute(_CREATE_TABLE)


def insert_incident(conn: duckdb.DuckDBPyConnection, incident: Incident) -> None:
    """Insert a single Incident (or replace if the id already exists)."""
    conn.execute(
        "INSERT OR REPLACE INTO incidents VALUES (?, ?, ?, ?, ?, ?, ?)",
        [
            incident.id,
            incident.title,
            incident.severity,
            incident.service,
            incident.status,
            incident.created_at.isoformat() if incident.created_at else None,
            incident.description,
        ],
    )
    logger.debug("Inserted incident %s", incident.id)


def update_incident(
    conn: duckdb.DuckDBPyConnection,
    incident_id: str,
    updates: dict,
) -> Optional[dict]:
    """Update fields on an existing incident. Returns updated record or None if not found."""
    if not _fetch_one(conn, "SELECT id FROM incidents WHERE id = ?", [incident_id]):
        return None
    valid = {k: v for k, v in updates.items() if k in _ALLOWED_UPDATE_FIELDS}
    if valid:
        set_clause = ", ".join(f"{k} = ?" for k in valid)
        conn.execute(
            f"UPDATE incidents SET {set_clause} WHERE id = ?",
            list(valid.values()) + [incident_id],
        )
        logger.info("Updated incident %s: fields=%s", incident_id, list(valid.keys()))
    return _fetch_one(conn, "SELECT * FROM incidents WHERE id = ?", [incident_id])


# ---- TODO functions — use _fetch_dicts / _fetch_one as building blocks ----

def get_all_incidents(conn: duckdb.DuckDBPyConnection) -> list[dict]:
    """Fetch all incidents as plain dicts (compatible with analysis functions).

    Returns:
        List of incident dicts ordered by id
    """
    # TODO: Implement in Module 4
    # Hint: return _fetch_dicts(conn, "SELECT * FROM incidents ORDER BY id")
    pass


def get_incident_by_id(conn: duckdb.DuckDBPyConnection, incident_id: str) -> Optional[dict]:
    """Fetch a single incident by ID, or None if not found."""
    # TODO: Implement in Module 4
    # Hint: return _fetch_one(conn, "SELECT * FROM incidents WHERE id = ?", [incident_id])
    pass


def filter_incidents(
    conn: duckdb.DuckDBPyConnection,
    severity: Optional[str] = None,
    service: Optional[str] = None,
) -> list[dict]:
    """Fetch incidents optionally filtered by severity and/or service.

    Hint:
        conditions, params = [], []
        if severity: conditions.append("severity = ?"); params.append(severity)
        if service:  conditions.append("service = ?");  params.append(service)
        where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
        return _fetch_dicts(conn, f"SELECT * FROM incidents {where} ORDER BY id", params)
    """
    # TODO: Implement in Module 4
    pass


def bulk_insert_incidents(conn: duckdb.DuckDBPyConnection, incidents: list[Incident]) -> int:
    """Insert multiple Incidents and return the count inserted.

    Hint: loop over incidents, call insert_incident for each, return len(incidents)
    """
    # TODO: Implement in Module 4
    pass


def delete_incident(conn: duckdb.DuckDBPyConnection, incident_id: str) -> bool:
    """Delete an incident by ID. Returns True if deleted, False if not found.

    Hint: use _fetch_one to check existence first; DELETE; return True/False
    """
    # TODO: Implement in Module 4
    pass
