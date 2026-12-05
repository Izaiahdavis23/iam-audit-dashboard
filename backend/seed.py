"""Fill the database with a demo audit, no AWS account needed.

Run: python seed.py
To audit a real account instead: python seed.py --aws  (uses your AWS credentials, read-only IAM calls)
"""
import sys
from datetime import datetime, timedelta, timezone

from app import db
from app.rules import audit

now = datetime.now(timezone.utc)
SAMPLE_USERS = [  # sample data for the demo
    {"name": "j.rivera", "attached_policies": ["AdministratorAccess"], "inline_policies": [],
     "mfa_enabled": True, "access_keys": []},
    {"name": "build-bot", "attached_policies": ["AmazonS3ReadOnlyAccess"], "inline_policies": ["deploy-temp"],
     "mfa_enabled": False,
     "access_keys": [{"id": "AKIAEXAMPLE0000B0T1", "created": now - timedelta(days=210), "status": "Active"}]},
    {"name": "m.chen", "attached_policies": [], "inline_policies": [], "mfa_enabled": False,
     "access_keys": [{"id": "AKIAEXAMPLE00000MC2", "created": now - timedelta(days=30), "status": "Active"}]},
    {"name": "a.okafor", "attached_policies": ["ReadOnlyAccess"], "inline_policies": [],
     "mfa_enabled": True,
     "access_keys": [{"id": "AKIAEXAMPLE00000AO3", "created": now - timedelta(days=95), "status": "Active"}]},
    {"name": "s.patel", "attached_policies": ["AdministratorAccess"], "inline_policies": [],
     "mfa_enabled": False, "access_keys": []},
    {"name": "k.nguyen", "attached_policies": [], "inline_policies": [], "mfa_enabled": True,
     "access_keys": [{"id": "AKIAEXAMPLE00000KN4", "created": now - timedelta(days=400), "status": "Inactive"}]},
]

if __name__ == "__main__":
    if "--aws" in sys.argv:
        from app.collector import collect_users
        users = collect_users()
    else:
        users = SAMPLE_USERS
    db.init_db()
    findings = audit(users)
    db.replace_findings(findings)
    print(f"Audited {len(users)} users -> saved {len(findings)} findings to {db.DB_PATH}")
