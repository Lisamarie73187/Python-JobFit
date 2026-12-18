from fastapi import APIRouter, HTTPException

from app.deps import DbConn
from app.models import ParseRequest, SavedJob
from app.services.parse import parse_job
from app.services.storage import get_job, save_job

router = APIRouter()


@router.post("/parse", response_model=SavedJob)
def parse(request: ParseRequest, conn: DbConn):
    job = parse_job(request.text)
    saved = get_job(conn, save_job(conn, job))
    if saved is None:
        raise HTTPException(status_code=500, detail="Saved job could not be read back")
    return saved
