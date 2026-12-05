"""The audit rules: the "recipes" of the kitchen.

Each rule looks at ONE IAM user and returns zero or more findings.
These are pure functions: plain data in, findings out, with no AWS calls.
That makes them easy to test.
"""
from __future__ import annotations  # lets Python 3.9 read the newer type-hint style
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

KEY_MAX_AGE = timedelta(days=90)
ADMIN_POLICIES = {"AdministratorAccess"}


@dataclass
class Finding:
    user: str
    rule: str
    severity: str  # "critical" | "high" | "medium"
    detail: str


def check_user(user: dict, now: datetime | None = None) -> list[Finding]:
    """Run every rule against one user.

    `user` looks like:
    {
        "name": "alice",
        "attached_policies": ["AdministratorAccess"],
        "inline_policies": [],
        "mfa_enabled": True,
        "access_keys": [{"id": "AKIA...", "created": datetime, "status": "Active"}],
    }
    """
    now = now or datetime.now(timezone.utc)
    findings: list[Finding] = []
    name = user["name"]

    # Rule 1 (critical): admin rights attached straight to a person, not through a group or role
    for policy in user.get("attached_policies", []):
        if policy in ADMIN_POLICIES:
            findings.append(Finding(name, "direct_admin_policy", "critical",
                                    f"{policy} is attached directly to the user"))

    # Rule 2 (high): an active access key older than 90 days
    for key in user.get("access_keys", []):
        age = now - key["created"]
        if key.get("status") == "Active" and age > KEY_MAX_AGE:
            findings.append(Finding(name, "old_access_key", "high",
                                    f"Access key {key['id'][-4:]} is {age.days} days old"))

    # Rule 3 (medium): no MFA device
    if not user.get("mfa_enabled", False):
        findings.append(Finding(name, "mfa_missing", "medium", "No MFA device is enabled"))

    # Rule 4 (medium): inline policies, which are hard to see and review
    for policy in user.get("inline_policies", []):
        findings.append(Finding(name, "inline_policy", "medium",
                                f"Inline policy '{policy}' should be a managed policy"))

    return findings


def audit(users: list[dict], now: datetime | None = None) -> list[Finding]:
    """Run the rules against every user."""
    return [f for u in users for f in check_user(u, now)]
