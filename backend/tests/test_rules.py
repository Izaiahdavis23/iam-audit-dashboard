"""Unit tests: taste each ingredient on its own."""
from datetime import datetime, timedelta, timezone

from app.rules import check_user

NOW = datetime(2026, 12, 4, tzinfo=timezone.utc)


def make_user(**overrides):
    """A clean, compliant user. Each test changes one thing to trigger one rule."""
    user = {"name": "test", "attached_policies": [], "inline_policies": [],
            "mfa_enabled": True, "access_keys": []}
    user.update(overrides)
    return user


def rules_of(findings):
    return {(f.rule, f.severity) for f in findings}


def test_clean_user_has_no_findings():
    assert check_user(make_user(), NOW) == []


def test_direct_admin_policy_is_critical():
    f = check_user(make_user(attached_policies=["AdministratorAccess"]), NOW)
    assert rules_of(f) == {("direct_admin_policy", "critical")}


def test_old_active_key_is_high():
    key = {"id": "AKIAOLDKEY0001", "created": NOW - timedelta(days=91), "status": "Active"}
    assert rules_of(check_user(make_user(access_keys=[key]), NOW)) == {("old_access_key", "high")}


def test_key_exactly_90_days_old_is_ok():
    # Edge case: the rule says OLDER than 90 days
    key = {"id": "AKIAEDGE000001", "created": NOW - timedelta(days=90), "status": "Active"}
    assert check_user(make_user(access_keys=[key]), NOW) == []


def test_old_inactive_key_is_ignored():
    key = {"id": "AKIAINACTIVE01", "created": NOW - timedelta(days=400), "status": "Inactive"}
    assert check_user(make_user(access_keys=[key]), NOW) == []


def test_missing_mfa_is_medium():
    assert rules_of(check_user(make_user(mfa_enabled=False), NOW)) == {("mfa_missing", "medium")}


def test_inline_policy_is_medium():
    f = check_user(make_user(inline_policies=["temp"]), NOW)
    assert rules_of(f) == {("inline_policy", "medium")}
