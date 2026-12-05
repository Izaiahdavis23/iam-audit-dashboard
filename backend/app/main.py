"""The API: the "waiter" between the React front end and the database.

Run it:   uvicorn app.main:app --reload
Docs:     http://localhost:8000/docs  (FastAPI builds these for free)
"""
from contextlib import asynccontextmanager
from typing import List, Literal, Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app import db


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()  # runs once when the server starts: make sure the table exists
    yield


app = FastAPI(title="IAM Audit Dashboard API", lifespan=lifespan)

# CORS: the browser blocks calls from React (port 5173) to the API (port 8000)
# unless the API says that origin is allowed.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET"],
    allow_headers=["Authorization"],
)

Severity = Literal["critical", "high", "medium"]


class FindingOut(BaseModel):
    """The shape of one finding in the JSON response; React mirrors this as a TypeScript type."""
    id: int
    user_name: str
    rule: str
    severity: Severity
    detail: str


class Summary(BaseModel):
    total: int
    critical: int
    high: int
    medium: int


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/findings", response_model=List[FindingOut])
def list_findings(severity: Optional[Severity] = None):
    """GET /findings or GET /findings?severity=critical
    A bad severity value gets an automatic 422 error, thanks to the Literal type."""
    return db.get_findings(severity)


@app.get("/summary", response_model=Summary)
def summary():
    rows = db.get_findings()
    counts = {s: sum(r["severity"] == s for r in rows) for s in ("critical", "high", "medium")}
    return Summary(total=len(rows), **counts)
