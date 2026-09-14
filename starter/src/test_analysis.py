"""Tests for incident analysis functions.

This module contains unit tests for the analysis module.
"""

import pytest
# from incident_analyzer import analysis  # Uncomment once analysis is implemented


@pytest.fixture
def sample_incidents():
    """Sample incident data for testing."""
    return [
        {
            "id": "INC001",
            "title": "Database connection failed",
            "severity": "critical",
            "service": "database",
            "status": "open",
            "description": "Primary database unreachable"
        },
        {
            "id": "INC002",
            "title": "High CPU usage",
            "severity": "high",
            "service": "api",
            "status": "open",
            "description": "API server CPU at 95%"
        },
        {
            "id": "INC003",
            "title": "Slow response times",
            "severity": "medium",
            "service": "api",
            "status": "resolved",
            "description": "Response times exceeded SLA"
        },
        {
            "id": "INC004",
            "title": "SSL certificate expiring",
            "severity": "low",
            "service": "web",
            "status": "open",
            "description": "Certificate expires in 7 days"
        },
    ]


def test_generate_summary_report(sample_incidents):
    """Test the full summary report — implement count_by_severity etc. first."""
    from incident_analyzer import analysis
    report = analysis.generate_summary_report(sample_incidents)
    assert "Total incidents: 4" in report
    assert "critical: 1" in report
    assert "api: 2" in report
    assert "High priority" in report


def test_count_by_severity(sample_incidents):
    """Test counting incidents by severity."""
    # TODO: Implement in Module 3
    # from incident_analyzer import analysis
    # result = analysis.count_by_severity(sample_incidents)
    # assert result == {"critical": 1, "high": 1, "medium": 1, "low": 1}
    pass


def test_count_by_service(sample_incidents):
    """Test counting incidents by service."""
    # TODO: Implement in Module 3
    # Hint: "api" should appear twice (INC002 and INC003)
    pass


def test_filter_by_severity(sample_incidents):
    """Test filtering incidents by severity."""
    # TODO: Implement in Module 3
    # Hint: filter for "high" should return only INC002
    pass


def test_get_high_priority_incidents(sample_incidents):
    """Test getting high priority incidents.

    Expected: INC001 (critical, open) and INC002 (high, open).
    INC003 excluded: medium severity. INC004 excluded: low severity.
    """
    # TODO: Implement in Module 3
    pass


# Edge case tests (Module 3 exercise) ------------------------------------------

def test_count_by_severity_empty_list():
    """Edge case: empty incident list should return empty dict."""
    # TODO: Implement in Module 3
    # from incident_analyzer import analysis
    # assert analysis.count_by_severity([]) == {}
    pass


def test_filter_by_severity_no_match(sample_incidents):
    """Edge case: filtering for a severity with no matches returns empty list."""
    # TODO: Implement in Module 3
    # from incident_analyzer import analysis
    # assert analysis.filter_by_severity(sample_incidents, "nonexistent") == []
    pass


def test_get_high_priority_excludes_resolved():
    """Edge case: a critical incident with status='resolved' must NOT be high priority."""
    # TODO: Implement in Module 3
    # from incident_analyzer import analysis
    # resolved_critical = [{"id": "X", "severity": "critical", "service": "api",
    #                        "status": "resolved", "title": "t", "description": "d"}]
    # assert analysis.get_high_priority_incidents(resolved_critical) == []
    pass
