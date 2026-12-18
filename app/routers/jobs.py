from fastapi import APIRouter, HTTPException

from app.deps import DbConn
from app.models import JobSummary, SavedJob
from app.services.storage import get_job, list_jobs

router = APIRouter()


@router.get("/jobs", response_model=list[JobSummary])
def jobs(conn: DbConn):
    return list_jobs(conn)


@router.get("/jobs/{job_id}", response_model=SavedJob)
def job_by_id(job_id: int, conn: DbConn):
    job = get_job(conn, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
