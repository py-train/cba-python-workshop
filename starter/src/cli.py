"""Command-line interface for Incident Analyzer."""

import logging
import typer
from pathlib import Path
from typing import Optional

from . import analysis, parser, db
from .models import incident_from_dict
from .db import DEFAULT_DB_PATH

logger = logging.getLogger(__name__)

app = typer.Typer(help="Incident Analyzer CLI")


def _load_from_file(file_path: Path) -> list[dict]:
    return parser.load_incidents(file_path)


def _load_from_db() -> list[dict]:
    conn = db.init_db(DEFAULT_DB_PATH)
    return db.get_all_incidents(conn)


def _resolve(source: str, file_path: Optional[Path]) -> list[dict]:
    if source == "db":
        return _load_from_db()
    if not file_path:
        typer.echo("Error: file_path required when --source is 'file'", err=True)
        raise typer.Exit(1)
    return _load_from_file(file_path)


# ---- Pre-implemented commands (use these as patterns for ingest and serve below) ----

@app.command()
def summary(
    file_path: Optional[Path] = typer.Argument(None, help="Path to incident data file"),
    source: str = typer.Option("file", help="Data source: file or db"),
):
    """Display a summary of incidents."""
    incidents = _resolve(source, file_path)
    logger.info("Running summary: %d incidents (source=%s)", len(incidents), source)
    typer.echo(analysis.generate_summary_report(incidents))


@app.command()
def search(
    file_path: Optional[Path] = typer.Argument(None, help="Path to incident data file"),
    severity: Optional[str] = typer.Option(None, help="Filter by severity"),
    service: Optional[str] = typer.Option(None, help="Filter by service"),
    source: str = typer.Option("file", help="Data source: file or db"),
):
    """Search and filter incidents."""
    if source == "db":
        conn = db.init_db(DEFAULT_DB_PATH)
        incidents = db.filter_incidents(conn, severity=severity, service=service)
    else:
        incidents = _resolve(source, file_path)
        if severity:
            incidents = analysis.filter_by_severity(incidents, severity)
        if service:
            incidents = [i for i in incidents if i["service"] == service]

    if not incidents:
        typer.echo("No incidents found.")
        return
    for inc in incidents:
        typer.echo(f"[{inc['severity'].upper()}] {inc['id']}: {inc['title']} ({inc['service']})")


@app.command()
def report(
    file_path: Optional[Path] = typer.Argument(None, help="Path to incident data file"),
    output_format: str = typer.Option("text", help="Output format: text or csv"),
    source: str = typer.Option("file", help="Data source: file or db"),
):
    """Generate a detailed report."""
    import csv as csv_mod, sys
    incidents = _resolve(source, file_path)
    if output_format == "csv":
        if not incidents:
            return
        writer = csv_mod.DictWriter(sys.stdout, fieldnames=incidents[0].keys())
        writer.writeheader()
        writer.writerows(incidents)
    else:
        typer.echo(analysis.generate_summary_report(incidents))


# ---- TODO commands ----

@app.command()
def ingest(file_path: Path = typer.Argument(..., help="Path to incident data file (JSON or CSV)")):
    """Load incidents from a file into the database.

    TODO: Implement in Module 4
    Pattern (follow the same wiring style as summary/search above):
        records = parser.load_incidents(file_path)
        incidents = [incident_from_dict(r) for r in records]
        conn = db.init_db(DEFAULT_DB_PATH)
        count = db.bulk_insert_incidents(conn, incidents)
        typer.echo(f"Ingested {count} incidents into {DEFAULT_DB_PATH}")
    """
    # TODO: Implement in Module 4
    typer.echo(f"[not implemented] ingest: {file_path}")


@app.command()
def serve(
    host: str = typer.Option("127.0.0.1", help="Host to bind"),
    port: int = typer.Option(8000, help="Port to listen on"),
):
    """Start the FastAPI server.

    TODO: Implement in Module 4
    Pattern:
        import uvicorn
        uvicorn.run("incident_analyzer.api:app", host=host, port=port, reload=False)
    """
    # TODO: Implement in Module 4
    typer.echo(f"[not implemented] serve on {host}:{port}")


if __name__ == "__main__":
    app()
