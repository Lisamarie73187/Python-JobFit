from fastapi import APIRouter, HTTPException

from app.deps import DbConn
from app.models import DiffedTailorResult, ErrorResponse, TailorRequest
from app.services.profile import load_profile
from app.services.storage import get_job
from app.services.tailor import tailor_job

router = APIRouter(
    tags=["tailor"],
    responses={
        404: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
        502: {"model": ErrorResponse},
    },
)


@router.post("/tailor", response_model=DiffedTailorResult)
def tailor(request: TailorRequest, conn: DbConn) -> DiffedTailorResult:
    """Tailor the profile's best-matching bullets to one saved job."""
    job = get_job(conn, request.job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return tailor_job(job, load_profile(), conn)
