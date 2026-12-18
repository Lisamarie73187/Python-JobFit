from fastapi import FastAPI, HTTPException

from app.models import JobPost, ParseRequest, Profile
from app.services.llm import LLMError
from app.services.parse import parse_job
from app.services.profile import all_tags, load_profile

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


@app.get("/profile", response_model=Profile)
def get_profile():
    return load_profile()


@app.get("/profile/skills", response_model=list[str])
def get_profile_skills():
    return all_tags(load_profile())
