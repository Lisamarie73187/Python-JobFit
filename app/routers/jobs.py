from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query

from app.deps import DbConn
from app.models import SQLITE_MAX_INTEGER, ErrorResponse, JobMatch, JobPage, JobSort, SavedJob
from app.services.match import match_job
from app.services.profile import load_profile
from app.services.storage import count_jobs, get_job, list_jobs

router = APIRouter(tags=["jobs"])


@router.get("/jobs", response_model=JobPage)
def jobs(
    conn: DbConn,
    sort: JobSort = "newest",
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0, le=1_000_000)] = 0,
    q: Annotated[str, Query(max_length=100)] = "",
) -> JobPage:
    """One page of saved jobs, plus how many match. q filters by title or company."""
    return JobPage(items=list_jobs(conn, sort, limit, offset, q), total=count_jobs(conn, q))


@router.get("/jobs/{job_id}", response_model=SavedJob, responses={404: {"model": ErrorResponse}})
def job_by_id(job_id: Annotated[int, Path(gt=0, le=SQLITE_MAX_INTEGER)], conn: DbConn) -> SavedJob:
    """One saved job with its full parsed details."""
    job = get_job(conn, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.get(
    "/jobs/{job_id}/match",
    response_model=JobMatch,
    responses={404: {"model": ErrorResponse}, 500: {"model": ErrorResponse}},
)
def job_match(job_id: Annotated[int, Path(gt=0, le=SQLITE_MAX_INTEGER)], conn: DbConn) -> JobMatch:
    """Which of a job's requirements your profile covers. Free: no Claude call."""
    job = get_job(conn, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return match_job(job, load_profile())
