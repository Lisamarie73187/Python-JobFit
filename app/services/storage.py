import json
import sqlite3
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

from app import config
from app.models import JobPost, JobSort, JobSummary, SalaryRange, SavedJob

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

CREATE TABLE IF NOT EXISTS tailor_cache (
    key TEXT PRIMARY KEY,
    result TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""

INSERT_JOB = """
INSERT INTO jobs (
    title, company, location, remote, must_haves, nice_to_haves,
    salary_min, salary_max, raw_text, created_at
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

SELECT_SUMMARY_COLUMNS = "id, title, company, location, remote, salary_min, salary_max, created_at"

# ORDER BY can't take a ? placeholder, so each allowed sort maps to fixed SQL text. User input
# only ever picks a key from this map; it never reaches the SQL itself.
ORDER_BY: dict[JobSort, str] = {"newest": "id DESC", "oldest": "id ASC"}


def init_db(path: Path | None = None) -> None:
    """Create the database file and the jobs table if they don't exist yet."""
    path = path or config.DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    try:
        conn.executescript(SCHEMA)
    finally:
        conn.close()


def get_connection(path: Path | None = None) -> sqlite3.Connection:
    """Open the database. Call init_db() once first so the table exists."""
    conn = sqlite3.connect(path or config.DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def get_db() -> Iterator[sqlite3.Connection]:
    """FastAPI dependency: one connection per request, closed afterward."""
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()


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
        datetime.now(UTC).isoformat(),
    )
    cursor = conn.execute(INSERT_JOB, values)
    conn.commit()
    if cursor.lastrowid is None:
        raise RuntimeError("Insert did not return a row id")
    return cursor.lastrowid


def _salary_from_row(row: sqlite3.Row) -> SalaryRange | None:
    if row["salary_min"] is None and row["salary_max"] is None:
        return None
    return SalaryRange(min=row["salary_min"], max=row["salary_max"])


def _row_to_job(row: sqlite3.Row) -> SavedJob:
    return SavedJob(
        id=row["id"],
        title=row["title"],
        company=row["company"],
        location=row["location"],
        remote=bool(row["remote"]),
        must_haves=json.loads(row["must_haves"]),
        nice_to_haves=json.loads(row["nice_to_haves"]),
        salary=_salary_from_row(row),
        raw_text=row["raw_text"],
        created_at=row["created_at"],
    )


def _row_to_summary(row: sqlite3.Row) -> JobSummary:
    return JobSummary(
        id=row["id"],
        title=row["title"],
        company=row["company"],
        location=row["location"],
        remote=bool(row["remote"]),
        salary=_salary_from_row(row),
        created_at=row["created_at"],
    )


def get_job(conn: sqlite3.Connection, job_id: int) -> SavedJob | None:
    """Return one saved job, or None if there is no such id."""
    row = conn.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    return _row_to_job(row) if row else None


def _search_filter(search: str) -> tuple[str, tuple[str, ...]]:
    """A WHERE clause matching title or company, and its ? values. Empty search matches all."""
    term = search.strip()
    if not term:
        return "", ()
    escaped = term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    pattern = f"%{escaped}%"
    return "WHERE title LIKE ? ESCAPE '\\' OR company LIKE ? ESCAPE '\\'", (pattern, pattern)


def list_jobs(
    conn: sqlite3.Connection,
    sort: JobSort = "newest",
    limit: int = 20,
    offset: int = 0,
    search: str = "",
) -> list[JobSummary]:
    """Return one page of saved job summaries, in the given order, optionally filtered."""
    where, values = _search_filter(search)
    sql = (
        f"SELECT {SELECT_SUMMARY_COLUMNS} FROM jobs {where} "
        f"ORDER BY {ORDER_BY[sort]} LIMIT ? OFFSET ?"
    )
    rows = conn.execute(sql, (*values, limit, offset)).fetchall()
    return [_row_to_summary(row) for row in rows]


def count_jobs(conn: sqlite3.Connection, search: str = "") -> int:
    """How many saved jobs match the search, or how many there are in total."""
    where, values = _search_filter(search)
    count: int = conn.execute(f"SELECT COUNT(*) FROM jobs {where}", values).fetchone()[0]
    return count
