"""Database layer: the "walk-in fridge".

Uses SQLite (real SQL, stored in a single file). Every query uses ? placeholders
(parameterized queries), so user input is always treated as data, never as SQL.
"""
from __future__ import annotations  # lets Python 3.9 read the newer type-hint style
import os
import sqlite3

from app.rules import Finding

DB_PATH = os.getenv("DB_PATH", "findings.db")


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # rows behave like dicts: row["user_name"]
    return conn


def init_db() -> None:
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS findings (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                user_name TEXT NOT NULL,
                rule      TEXT NOT NULL,
                severity  TEXT NOT NULL CHECK (severity IN ('critical','high','medium')),
                detail    TEXT NOT NULL
            )
        """)


def replace_findings(findings: list[Finding]) -> None:
    """Swap in a fresh audit: delete the old rows and insert the new ones in one transaction."""
    with connect() as conn:  # the with-block commits only if everything succeeds
        conn.execute("DELETE FROM findings")
        conn.executemany(
            "INSERT INTO findings (user_name, rule, severity, detail) VALUES (?, ?, ?, ?)",
            [(f.user, f.rule, f.severity, f.detail) for f in findings],
        )


def get_findings(severity: str | None = None) -> list[dict]:
    order = "CASE severity WHEN 'critical' THEN 1 WHEN 'high' THEN 2 ELSE 3 END, user_name"
    with connect() as conn:
        if severity:
            rows = conn.execute(
                f"SELECT * FROM findings WHERE severity = ? ORDER BY {order}", (severity,)
            ).fetchall()
        else:
            rows = conn.execute(f"SELECT * FROM findings ORDER BY {order}").fetchall()
    return [dict(r) for r in rows]
