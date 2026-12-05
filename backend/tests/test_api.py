"""API tests: order a dish through the waiter and check what comes back."""
import pytest
from fastapi.testclient import TestClient

from app import db
from app.rules import Finding


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Each test gets its own throwaway database file
    monkeypatch.setattr(db, "DB_PATH", str(tmp_path / "test.db"))
    db.init_db()
    db.replace_findings([
        Finding("alice", "direct_admin_policy", "critical", "admin"),
        Finding("bob", "mfa_missing", "medium", "no mfa"),
        Finding("bob", "old_access_key", "high", "old key"),
    ])
    from app.main import app
    return TestClient(app)


def test_list_all_findings_sorted_by_severity(client):
    r = client.get("/findings")
    assert r.status_code == 200
    assert [f["severity"] for f in r.json()] == ["critical", "high", "medium"]


def test_filter_by_severity(client):
    r = client.get("/findings", params={"severity": "medium"})
    assert [f["user_name"] for f in r.json()] == ["bob"]


def test_bad_severity_is_rejected(client):
    assert client.get("/findings", params={"severity": "banana"}).status_code == 422


def test_injection_attempt_is_just_data(client):
    # The Literal type rejects it first; if it ever got through, the ? placeholder would treat it as text
    r = client.get("/findings", params={"severity": "medium' OR '1'='1"})
    assert r.status_code == 422


def test_summary_counts(client):
    assert client.get("/summary").json() == {"total": 3, "critical": 1, "high": 1, "medium": 1}
