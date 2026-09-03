"""Tests for Challenge 03 — Log Line Analysis.

Do not modify this file. All 17 tests should pass when challenge.py is complete.
"""

import pytest
from challenge import (
    parse_log_line,
    count_by_level,
    get_services,
    filter_by_level,
    most_active_service,
    error_summary,
)


# ── fixtures ──────────────────────────────────────────────────────────────

@pytest.fixture
def sample_logs():
    return [
        "2026-08-28 08:00:12 | ERROR | auth-service | Failed login for user admin",
        "2026-08-28 08:01:45 | WARNING | payment-api | Retry attempt 3 for txn 9812",
        "2026-08-28 08:01:50 | INFO | auth-service | User admin locked after 5 attempts",
        "2026-08-28 08:02:10 | ERROR | payment-api | Transaction 9812 timed out",
        "2026-08-28 08:03:00 | INFO | scheduler | Daily cleanup job started",
    ]


@pytest.fixture
def logs_with_malformed():
    return [
        "2026-08-28 08:00:12 | ERROR | auth-service | Failed login for user admin",
        "this line is totally broken",
        "",
        "2026-08-28 08:03:00 | INFO | scheduler | Daily cleanup job started",
        "only | two | parts",
    ]


# ── parse_log_line ────────────────────────────────────────────────────────

class TestParseLogLine:
    def test_valid_line(self):
        line = "2026-08-28 08:00:12 | ERROR | auth-service | Failed login for user admin"
        result = parse_log_line(line)
        assert result == {
            "timestamp": "2026-08-28 08:00:12",
            "level": "ERROR",
            "service": "auth-service",
            "message": "Failed login for user admin",
        }

    def test_strips_whitespace(self):
        line = "  2026-08-28 09:00:00  |  WARNING  |  my-service  |  something happened  "
        result = parse_log_line(line)
        assert result["level"] == "WARNING"
        assert result["service"] == "my-service"

    def test_malformed_returns_none(self):
        assert parse_log_line("no pipes here") is None
        assert parse_log_line("only | one pipe") is None
        assert parse_log_line("") is None

    def test_message_with_pipe(self):
        line = "2026-08-28 10:00:00 | INFO | svc | msg with | pipe inside"
        result = parse_log_line(line)
        assert result is not None
        assert result["message"] == "msg with | pipe inside"


# ── count_by_level ────────────────────────────────────────────────────────

class TestCountByLevel:
    def test_basic_counts(self, sample_logs):
        counts = count_by_level(sample_logs)
        assert counts == {"ERROR": 2, "WARNING": 1, "INFO": 2}

    def test_skips_malformed(self, logs_with_malformed):
        counts = count_by_level(logs_with_malformed)
        assert counts == {"ERROR": 1, "INFO": 1}

    def test_empty_list(self):
        assert count_by_level([]) == {}


# ── get_services ──────────────────────────────────────────────────────────

class TestGetServices:
    def test_sorted_unique(self, sample_logs):
        assert get_services(sample_logs) == ["auth-service", "payment-api", "scheduler"]

    def test_empty_list(self):
        assert get_services([]) == []


# ── filter_by_level ───────────────────────────────────────────────────────

class TestFilterByLevel:
    def test_filter_errors(self, sample_logs):
        results = filter_by_level(sample_logs, "ERROR")
        assert len(results) == 2
        assert all(r["level"] == "ERROR" for r in results)

    def test_case_insensitive(self, sample_logs):
        results = filter_by_level(sample_logs, "error")
        assert len(results) == 2

    def test_no_matches(self, sample_logs):
        assert filter_by_level(sample_logs, "DEBUG") == []


# ── most_active_service ──────────────────────────────────────────────────

class TestMostActiveService:
    def test_returns_busiest(self, sample_logs):
        result = most_active_service(sample_logs)
        assert result in ("auth-service", "payment-api")

    def test_empty_returns_blank(self):
        assert most_active_service([]) == ""

    def test_all_malformed(self):
        assert most_active_service(["bad line", "another bad"]) == ""


# ── error_summary ─────────────────────────────────────────────────────────

class TestErrorSummary:
    def test_groups_errors(self, sample_logs):
        summary = error_summary(sample_logs)
        assert summary == {
            "auth-service": ["Failed login for user admin"],
            "payment-api": ["Transaction 9812 timed out"],
        }

    def test_no_errors(self):
        logs = ["2026-08-28 08:00:00 | INFO | svc | all good"]
        assert error_summary(logs) == {}
