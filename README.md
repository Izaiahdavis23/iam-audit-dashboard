# IAM Audit Dashboard

A full-stack security tool: Python audit rules for AWS IAM users, served by a FastAPI REST API from a SQL database, with a React + TypeScript dashboard (in progress).

## Backend quick start
```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v                 # 13 tests: rules, fake-AWS collector (moto), API
python seed.py            # demo data -> findings.db
uvicorn app.main:app --reload
```
Open http://localhost:8000/docs to try the API.

| Endpoint | Returns |
|---|---|
| `GET /health` | `{"status":"ok"}` |
| `GET /findings?severity=critical` | findings, worst first (filter optional) |
| `GET /summary` | counts per severity |

## Audit rules
| Rule | Severity |
|---|---|
| AdministratorAccess attached directly to a user | critical |
| Active access key older than 90 days | high |
| No MFA device | medium |
| Inline policy on a user | medium |
