"""Tests for incident analysis functions.

This module contains unit tests for the analysis module.
"""

import pytest
# TODO: Import analysis functions once implemented
# from incident_analyzer import analysis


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


def test_count_by_severity(sample_incidents):
    """Test counting incidents by severity."""
    # TODO: Implement in Module 3
    # Hint: Call analysis.count_by_severity and assert expected counts
    pass


def test_count_by_service(sample_incidents):
    """Test counting incidents by service."""
    # TODO: Implement in Module 3
    pass


def test_filter_by_severity(sample_incidents):
    """Test filtering incidents by severity."""
    # TODO: Implement in Module 3
    pass


def test_get_high_priority_incidents(sample_incidents):
    """Test getting high priority incidents."""
    # TODO: Implement in Module 3
    # Hint: Should return INC001 and INC002 (critical/high severity, open status)
    pass


# TODO: Add more tests for edge cases:
# - Empty incident list
# - Missing severity field
# - Invalid severity values