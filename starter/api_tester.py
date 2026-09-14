"""
api_tester.py — test the Incident Analyzer API using the requests library.

Cross-platform alternative to curl/bash. Works on Windows, macOS, and Linux.

Start the server first:
    cd starter
    incident-analyzer serve

Then run this script:
    python api_tester.py
"""
import requests

BASE = "http://127.0.0.1:8000"


# ---- Pre-implemented (study these as patterns for the TODO functions below) ----

def test_get_summary() -> None:
    """Fetch and print the incident summary report."""
    resp = requests.get(f"{BASE}/incidents/summary")
    resp.raise_for_status()
    print("=== Summary ===")
    print(resp.json()["summary"])
    print()


def test_list_incidents(severity: str | None = None) -> None:
    """List incidents with an optional severity filter."""
    params = {"severity": severity} if severity else {}
    resp = requests.get(f"{BASE}/incidents", params=params)
    resp.raise_for_status()
    incidents = resp.json()
    label = f"severity={severity}" if severity else "all"
    print(f"=== Incidents ({label}) ===")
    for inc in incidents:
        print(f"  [{inc['severity'].upper()}] {inc['id']}: {inc['title']}")
    print()


# ---- TODO functions (implement these in Module 4) ----

def test_create_incident() -> None:
    """TODO: POST /incidents with a new incident dict and print the created record.

    Hints:
    - Use requests.post(url, json={...})
    - The body needs: id, title, severity, service, status, description
    - Check resp.status_code == 201
    """
    # TODO: Implement in Module 4
    pass


def test_get_incident_by_id(incident_id: str) -> None:
    """TODO: GET /incidents/{incident_id} and print the result.

    Hints:
    - Use requests.get(f"{BASE}/incidents/{incident_id}")
    - Handle 404: print a friendly message instead of raising
    """
    # TODO: Implement in Module 4
    pass


def test_delete_incident(incident_id: str) -> None:
    """TODO: DELETE /incidents/{incident_id} and confirm deletion.

    Hints:
    - Use requests.delete(url)
    - Status 204 = success, 404 = not found
    - Print whether deletion succeeded or the incident was not found
    """
    # TODO: Implement in Module 4
    pass


if __name__ == "__main__":
    print("Testing Incident Analyzer API...")
    print("Make sure the server is running: incident-analyzer serve\n")

    test_get_summary()
    test_list_incidents()
    test_list_incidents(severity="critical")

    # TODO: uncomment after implementing the functions above:
    # test_create_incident()
    # test_get_incident_by_id("INC001")
    # test_delete_incident("INC999")
