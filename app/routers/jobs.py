from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query

from app.deps import DbConn
from app.models import SQLITE_MAX_INTEGER, ErrorResponse, JobPage, JobSort, SavedJob
from app.services.storage import count_jobs, get_job, list_jobs

router = APIRouter(tags=["jobs"])


@router.get("/jobs", response_model=JobPage)
def jobs(
    conn: DbConn,
    sort: JobSort = "newest",
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0, le=1_000_000)] = 0,
) -> JobPage:
    """One page of saved jobs, plus how many there are in total."""
    return JobPage(items=list_jobs(conn, sort, limit, offset), total=count_jobs(conn))


@router.get("/jobs/{job_id}", response_model=SavedJob, responses={404: {"model": ErrorResponse}})
def job_by_id(job_id: Annotated[int, Path(gt=0, le=SQLITE_MAX_INTEGER)], conn: DbConn) -> SavedJob:
    """One saved job with its full parsed details."""
    job = get_job(conn, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
