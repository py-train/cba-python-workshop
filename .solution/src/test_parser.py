"""Tests for parser and record-level validation."""

import json
import pytest
from pathlib import Path

from . import parser
from .models import incident_from_dict


# ---- File-level errors -------------------------------------------------------

def test_read_json_file_not_found():
    with pytest.raises(FileNotFoundError):
        parser.read_json_file(Path("nonexistent.json"))


def test_read_json_file_invalid_json(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text("{ not valid json }")
    with pytest.raises(json.JSONDecodeError):
        parser.read_json_file(bad)


def test_load_incidents_unsupported_format(tmp_path):
    tsv = tmp_path / "data.tsv"
    tsv.write_text("id\ttitle\n")
    with pytest.raises(ValueError, match="Unsupported"):
        parser.load_incidents(tsv)


def test_read_csv_file_not_found():
    with pytest.raises(FileNotFoundError):
        parser.read_csv_file(Path("nonexistent.csv"))


# ---- Record-level validation (models boundary) -------------------------------

def test_incident_from_dict_missing_title():
    with pytest.raises(ValueError, match="Missing required fields"):
        incident_from_dict({
            "id": "INC021", "severity": "medium",
            "service": "database", "status": "open",
            "description": "Missing title field",
        })


def test_incident_from_dict_missing_id():
    with pytest.raises(ValueError, match="Missing required fields"):
        incident_from_dict({
            "title": "No ID", "severity": "low",
            "service": "web", "status": "resolved",
            "description": "Missing id field",
        })


def test_incident_from_dict_invalid_severity():
    with pytest.raises(ValueError, match="severity"):
        incident_from_dict({
            "id": "INC023", "title": "Bad severity",
            "severity": "catastrophic", "service": "auth",
            "status": "open", "description": "Not a real severity",
        })


def test_incident_from_dict_null_created_at():
    """null created_at should be accepted and stored as None."""
    inc = incident_from_dict({
        "id": "INC025", "title": "Null timestamp",
        "severity": "medium", "service": "worker",
        "status": "investigating", "description": "created_at is null",
        "created_at": None,
    })
    assert inc.created_at is None


def test_incident_from_dict_extra_fields_ignored():
    """Extra fields in the dict should not raise — they're just ignored."""
    inc = incident_from_dict({
        "id": "INC024", "title": "Extra fields",
        "severity": "low", "service": "cache",
        "status": "resolved", "description": "Has extra fields",
        "assigned_to": "alice", "ticket_url": "https://jira.example.com/INC024",
    })
    assert inc.id == "INC024"


# ---- Integration: skip-and-warn behaviour ------------------------------------

def test_load_malformed_file_returns_raw_dicts(tmp_path):
    """parser.load_incidents returns raw dicts — it does NOT validate records."""
    data = [
        {"id": "INC020", "title": "Valid", "severity": "high",
         "service": "api", "status": "open", "description": "ok"},
        {"severity": "medium", "service": "db", "status": "open",
         "description": "missing id and title"},
    ]
    f = tmp_path / "mixed.json"
    f.write_text(json.dumps(data))
    records = parser.load_incidents(f)
    assert len(records) == 2  # parser returns all raw dicts, no skipping


def test_skip_invalid_records_on_ingest(tmp_path):
    """Caller (ingest loop) skips invalid records; valid ones go through."""
    data = [
        {"id": "INC020", "title": "Valid", "severity": "high",
         "service": "api", "status": "open", "description": "ok"},
        {"severity": "medium", "service": "db",
         "status": "open", "description": "missing id and title"},
        {"id": "INC023", "title": "Bad severity", "severity": "catastrophic",
         "service": "auth", "status": "open", "description": "invalid severity"},
    ]
    f = tmp_path / "mixed.json"
    f.write_text(json.dumps(data))

    records = parser.load_incidents(f)
    incidents, skipped = [], 0
    for record in records:
        try:
            incidents.append(incident_from_dict(record))
        except ValueError:
            skipped += 1

    assert len(incidents) == 1
    assert incidents[0].id == "INC020"
    assert skipped == 2
