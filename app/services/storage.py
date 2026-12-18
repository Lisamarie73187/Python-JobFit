import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from app.models import JobPost, SalaryRange, SavedJob

DB_PATH = Path(__file__).parent.parent.parent / "data" / "jobfit.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    company TEXT NOT NULL,
    location TEXT,
    remote INTEGER NOT NULL,
    must_haves TEXT NOT NULL,
    nice_to_haves TEXT NOT NULL,
    salary_min INTEGER,
    salary_max INTEGER,
    raw_text TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""


INSERT_JOB = """
INSERT INTO jobs (
    title, company, location, remote, must_haves, nice_to_haves,
    salary_min, salary_max, raw_text, created_at
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""


def get_connection(path: Path = DB_PATH) -> sqlite3.Connection:
    """Open the database, creating the file and the table if needed."""
    path.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def save_job(conn: sqlite3.Connection, job: JobPost) -> int:
    """Insert a parsed job and return its new id."""
    values = (
        job.title,
        job.company,
        job.location,
        int(job.remote),
        json.dumps(job.must_haves),
        json.dumps(job.nice_to_haves),
        job.salary.min if job.salary else None,
        job.salary.max if job.salary else None,
        job.raw_text,
        datetime.now(timezone.utc).isoformat(),
    )
    cursor = conn.execute(INSERT_JOB, values)
    conn.commit()
    return cursor.lastrowid


def _row_to_job(row: sqlite3.Row) -> SavedJob:
    salary = None
    if row["salary_min"] is not None or row["salary_max"] is not None:
        salary = SalaryRange(min=row["salary_min"], max=row["salary_max"])
    return SavedJob(
        id=row["id"],
        title=row["title"],
        company=row["company"],
        location=row["location"],
        remote=bool(row["remote"]),
        must_haves=json.loads(row["must_haves"]),
        nice_to_haves=json.loads(row["nice_to_haves"]),
        salary=salary,
        raw_text=row["raw_text"],
        created_at=row["created_at"],
    )


def get_job(conn: sqlite3.Connection, job_id: int) -> SavedJob | None:
    """Return one saved job, or None if there is no such id."""
    row = conn.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    return _row_to_job(row) if row else None


def list_jobs(conn: sqlite3.Connection) -> list[SavedJob]:
    """Return every saved job, newest first."""
    rows = conn.execute("SELECT * FROM jobs ORDER BY id DESC").fetchall()
    return [_row_to_job(row) for row in rows]
