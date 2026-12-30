from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.deps import DbConn
from app.models import DiffedTailorResult, ErrorResponse, TailorRequest, TailorStreamEvents
from app.services.profile import load_profile
from app.services.storage import get_job
from app.services.tailor import tailor_events, tailor_job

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


@router.post("/tailor/stream", responses={200: {"model": TailorStreamEvents}})
def tailor_streamed(request: TailorRequest, conn: DbConn) -> StreamingResponse:
    """Stream tailored suggestions as server-sent events, each as soon as it is judged."""
    job = get_job(conn, request.job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    events = tailor_events(job, load_profile(), conn)
    return StreamingResponse(events, media_type="text/event-stream")
