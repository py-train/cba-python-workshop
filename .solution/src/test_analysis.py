"""Tests for incident analysis functions."""

import pytest
from . import analysis


@pytest.fixture
def sample_incidents():
    return [
        {"id": "INC001", "title": "Database connection failed", "severity": "critical",
         "service": "database", "status": "open",        "description": "Primary database unreachable"},
        {"id": "INC002", "title": "High CPU usage",            "severity": "high",
         "service": "api",      "status": "open",        "description": "API server CPU at 95%"},
        {"id": "INC003", "title": "Slow response times",       "severity": "medium",
         "service": "api",      "status": "resolved",    "description": "Response times exceeded SLA"},
        {"id": "INC004", "title": "SSL certificate expiring",  "severity": "low",
         "service": "web",      "status": "open",        "description": "Certificate expires in 7 days"},
    ]


def test_count_by_severity(sample_incidents):
    result = analysis.count_by_severity(sample_incidents)
    assert result == {"critical": 1, "high": 1, "medium": 1, "low": 1}


def test_count_by_service(sample_incidents):
    result = analysis.count_by_service(sample_incidents)
    assert result == {"database": 1, "api": 2, "web": 1}


def test_filter_by_severity(sample_incidents):
    result = analysis.filter_by_severity(sample_incidents, "high")
    assert len(result) == 1
    assert result[0]["id"] == "INC002"


def test_filter_by_severity_no_match(sample_incidents):
    assert analysis.filter_by_severity(sample_incidents, "nonexistent") == []


def test_get_high_priority_incidents(sample_incidents):
    result = analysis.get_high_priority_incidents(sample_incidents)
    ids = {i["id"] for i in result}
    assert ids == {"INC001", "INC002"}


def test_get_high_priority_excludes_resolved():
    incidents = [{"id": "X", "severity": "critical", "service": "api",
                  "status": "resolved", "title": "t", "description": "d"}]
    assert analysis.get_high_priority_incidents(incidents) == []


def test_generate_summary_report(sample_incidents):
    report = analysis.generate_summary_report(sample_incidents)
    assert "Total incidents: 4" in report
    assert "critical: 1" in report
    assert "api: 2" in report
    assert "High priority" in report


def test_generate_summary_report_empty():
    report = analysis.generate_summary_report([])
    assert report == "No incidents to report."


def test_empty_input():
    assert analysis.count_by_severity([]) == {}
    assert analysis.count_by_service([]) == {}
    assert analysis.filter_by_severity([], "critical") == []
    assert analysis.get_high_priority_incidents([]) == []
