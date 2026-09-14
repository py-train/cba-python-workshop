"""DuckDB persistence layer for incident data."""

import logging
import duckdb
from pathlib import Path
from typing import Optional

from .models import Incident, to_db_dict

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


def _fetch_dicts(conn: duckdb.DuckDBPyConnection, sql: str, params: list | None = None) -> list[dict]:
    conn.execute(sql, params or [])
    cols = [d[0] for d in conn.description]
    return [dict(zip(cols, row)) for row in conn.fetchall()]


def init_db(db_path: Path = DEFAULT_DB_PATH) -> duckdb.DuckDBPyConnection:
    conn = duckdb.connect(str(db_path))
    create_incidents_table(conn)
    logger.info("Initialized database at %s", db_path)
    return conn


def create_incidents_table(conn: duckdb.DuckDBPyConnection) -> None:
    conn.execute(_CREATE_TABLE)


def insert_incident(conn: duckdb.DuckDBPyConnection, incident: Incident) -> None:
    d = to_db_dict(incident)
    conn.execute(
        "INSERT OR REPLACE INTO incidents VALUES (?, ?, ?, ?, ?, ?, ?)",
        [d["id"], d["title"], d["severity"], d["service"], d["status"], d["created_at"], d["description"]],
    )
    logger.debug("Inserted incident %s", incident.id)


def bulk_insert_incidents(conn: duckdb.DuckDBPyConnection, incidents: list[Incident]) -> int:
    for incident in incidents:
        insert_incident(conn, incident)
    logger.info("Bulk inserted %d incidents", len(incidents))
    return len(incidents)


def get_all_incidents(conn: duckdb.DuckDBPyConnection) -> list[dict]:
    rows = _fetch_dicts(conn, "SELECT * FROM incidents ORDER BY id")
    logger.debug("get_all_incidents: returned %d rows", len(rows))
    return rows


def get_incident_by_id(conn: duckdb.DuckDBPyConnection, incident_id: str) -> Optional[dict]:
    rows = _fetch_dicts(conn, "SELECT * FROM incidents WHERE id = ?", [incident_id])
    return rows[0] if rows else None


def filter_incidents(
    conn: duckdb.DuckDBPyConnection,
    severity: Optional[str] = None,
    service: Optional[str] = None,
) -> list[dict]:
    conditions, params = [], []
    if severity:
        conditions.append("severity = ?")
        params.append(severity)
    if service:
        conditions.append("service = ?")
        params.append(service)
    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    rows = _fetch_dicts(conn, f"SELECT * FROM incidents {where} ORDER BY id", params)
    logger.debug("filter_incidents(severity=%s, service=%s): %d results", severity, service, len(rows))
    return rows


def update_incident(
    conn: duckdb.DuckDBPyConnection,
    incident_id: str,
    updates: dict,
) -> Optional[dict]:
    if not get_incident_by_id(conn, incident_id):
        return None
    valid = {k: v for k, v in updates.items() if k in _ALLOWED_UPDATE_FIELDS}
    if valid:
        set_clause = ", ".join(f"{k} = ?" for k in valid)
        conn.execute(
            f"UPDATE incidents SET {set_clause} WHERE id = ?",
            list(valid.values()) + [incident_id],
        )
        logger.info("Updated incident %s: fields=%s", incident_id, list(valid.keys()))
    return get_incident_by_id(conn, incident_id)


def delete_incident(conn: duckdb.DuckDBPyConnection, incident_id: str) -> bool:
    if not get_incident_by_id(conn, incident_id):
        logger.debug("delete_incident: %s not found", incident_id)
        return False
    conn.execute("DELETE FROM incidents WHERE id = ?", [incident_id])
    logger.info("Deleted incident %s", incident_id)
    return True
