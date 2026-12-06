# IAM Audit Dashboard

![CI](https://github.com/Izaiahdavis23/iam-audit-dashboard/actions/workflows/ci.yml/badge.svg)

A full-stack security tool. Python rules audit AWS IAM users for risky settings, a FastAPI REST API serves the findings from a SQL database, and a React + TypeScript dashboard shows them with severity counts and a filter.

![Dashboard filtered to critical findings](docs/screenshot.png)

## The problem

Cloud accounts collect risky IAM settings quietly: an admin policy attached straight to a person, access keys nobody has rotated in months, users without MFA. Each is a common way in for attackers. This project turns a weekly audit into something a team can read at a glance: what's wrong, for whom, and how bad.

## What it does

| Rule | Severity |
|---|---|
| AdministratorAccess attached directly to a user | critical |
| Active access key older than 90 days | high |
| No MFA device | medium |
| Inline policy on a user | medium |

The dashboard shows a count per severity, a table of every finding with a colored severity badge, and a filter that asks the API for one severity at a time.

## How it fits together

```mermaid
flowchart LR
    subgraph Browser["Browser :5173"]
        UI["React + TypeScript<br/>App state: findings, summary, severity"]
    end
    subgraph Server["Server :8000"]
        API["FastAPI<br/>GET /findings?severity=  GET /summary"]
        DB[("SQLite<br/>findings table")]
        Rules["rules.py<br/>4 audit rules"]
        Collector["collector.py<br/>Boto3 → IAM"]
    end
    UI -- "fetch (CORS: :5173 only)" --> API
    API -- "parameterized SQL" --> DB
    Collector --> Rules --> DB
```

**Read side:** every page load or filter change is one round trip. The React app keeps the chosen severity in state, a `useEffect` re-fetches `/findings?severity=…` when it changes, FastAPI validates the value (anything else is a 422), and `db.py` runs a parameterized query.

**Write side:** `collector.py` reads IAM users with Boto3, `rules.py` turns them into findings, and `db.py` replaces the table in one transaction. `seed.py` does the same with demo users so the app runs without an AWS account.

## Tech

| Layer | Choice | Why |
|---|---|---|
| Front end | React 19, TypeScript, Vite | Typed components; the `Finding` type mirrors the API's `FindingOut` model |
| API | FastAPI + Pydantic | Request validation and response shapes from type hints; free docs at `/docs` |
| Database | SQLite | Zero setup for a demo; all SQL lives in `db.py`, so moving to Postgres is one module |
| Cloud | Boto3 (AWS IAM) | The audit itself; tested against a fake AWS with moto |
| Tests | pytest + moto | 13 tests: rules, collector against fake AWS, API |
| CI | GitHub Actions | ruff + pytest, ESLint + type check + build, Gitleaks secret scan |

## Run it locally

Backend (Python 3.9+):
```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v                 # 13 tests
python seed.py            # demo data -> findings.db
uvicorn app.main:app --reload
```
API docs: http://localhost:8000/docs

Front end (Node 20+), in a second terminal:
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173.

| Endpoint | Returns |
|---|---|
| `GET /health` | `{"status":"ok"}` |
| `GET /findings?severity=critical` | findings, worst first (filter optional) |
| `GET /summary` | `{"total":8,"critical":2,"high":2,"medium":4}` |

## Security choices

- **Parameterized queries** everywhere (`WHERE severity = ?`), so input is always data, never SQL.
- **Input validation:** `severity` is a `Literal["critical","high","medium"]`; anything else gets a 422 before it reaches the database.
- **CORS** allows only the dashboard's origin (`http://localhost:5173`) and only `GET`.
- **Secret scanning** with Gitleaks on every push and pull request; `.env` is git-ignored.
- **Accessible UI:** badges always show the severity word, not just a color; the table has a caption; errors use `role="alert"`.

## Challenges

- **Two servers, two ports.** The browser blocked the React app from calling the API until the API's CORS settings named the dashboard's origin.
- **One source of truth for the filter.** The dropdown and the table both depend on the chosen severity, so that state lives in `App` and the dropdown reports changes through an `onChange` callback prop.
- **Matching types on both sides.** The TypeScript `Finding` type mirrors the Pydantic `FindingOut` model field for field, so a shape change shows up as a compile error.
- **Python 3.9 on the dev machine.** The backend keeps 3.9-compatible type hints (`Optional[...]`, `from __future__ import annotations`), and CI runs 3.9 to match.

## Next steps

- Okta login (OIDC authorization code flow with PKCE) and a FastAPI check of the Bearer access token: signature, expiry, issuer, audience.
- Postgres in place of SQLite, plus an index on `user_name` for per-user lookups.
- Docker Compose for API, front end and database.
- Run the audit weekly as an AWS Lambda on an EventBridge schedule, writing reports to a private, versioned S3 bucket.
