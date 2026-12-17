from fastapi import FastAPI, HTTPException

from app.models import JobPost, ParseRequest
from app.services.llm import LLMError
from app.services.parse import parse_job

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/jobs/validate")
def validate_job(job: JobPost):
    return job


@app.post("/parse", response_model=JobPost)
def parse(request: ParseRequest):
    try:
        return parse_job(request.text)
    except LLMError as e:
        raise HTTPException(status_code=502, detail=str(e))
