"""api_tester.py — full implementation of the Incident Analyzer API tester."""
import requests
import sys

BASE = "http://127.0.0.1:8000"


def _check(resp: requests.Response, expected: int = 200) -> dict | list | None:
    if resp.status_code == 404:
        print("  Not found (404)")
        return None
    if resp.status_code == 204:
        return None
    resp.raise_for_status()
    return resp.json()


def test_get_summary() -> None:
    resp = requests.get(f"{BASE}/incidents/summary")
    data = _check(resp)
    if data:
        print("=== Summary ===")
        print(data["summary"])
        print()


def test_list_incidents(severity: str | None = None) -> None:
    params = {"severity": severity} if severity else {}
    resp = requests.get(f"{BASE}/incidents", params=params)
    incidents = _check(resp) or []
    label = f"severity={severity}" if severity else "all"
    print(f"=== Incidents ({label}) ===")
    for inc in incidents:
        print(f"  [{inc['severity'].upper()}] {inc['id']}: {inc['title']}")
    print()


def test_create_incident() -> None:
    new_incident = {
        "id": "INC999",
        "title": "Test incident from api_tester",
        "severity": "low",
        "service": "api",
        "status": "open",
        "description": "Created by api_tester.py",
    }
    resp = requests.post(f"{BASE}/incidents", json=new_incident)
    data = _check(resp, expected=201)
    if data:
        print(f"=== Created: {data['id']} ===")
        print(f"  {data['title']} ({data['severity']})")
        print()


def test_get_incident_by_id(incident_id: str) -> None:
    resp = requests.get(f"{BASE}/incidents/{incident_id}")
    data = _check(resp)
    if data:
        print(f"=== Incident {incident_id} ===")
        for k, v in data.items():
            print(f"  {k}: {v}")
        print()


def test_delete_incident(incident_id: str) -> None:
    resp = requests.delete(f"{BASE}/incidents/{incident_id}")
    if resp.status_code == 404:
        print(f"  Incident {incident_id} not found — nothing to delete")
    elif resp.status_code == 204:
        print(f"  Deleted incident {incident_id}")
    else:
        resp.raise_for_status()
    print()


if __name__ == "__main__":
    print("Testing Incident Analyzer API...")
    print("Make sure the server is running: incident-analyzer serve\n")

    test_get_summary()
    test_list_incidents()
    test_list_incidents(severity="critical")
    test_create_incident()
    test_get_incident_by_id("INC001")
    test_get_incident_by_id("INC999")
    test_delete_incident("INC999")
    test_delete_incident("INC999")  # second call: should say "not found"
