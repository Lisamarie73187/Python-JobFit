from fastapi import APIRouter

from app.models import ErrorResponse, Profile
from app.services.profile import all_tags, load_profile

router = APIRouter(tags=["profile"], responses={500: {"model": ErrorResponse}})


@router.get("/profile", response_model=Profile)
def get_profile():
    return load_profile()


@router.get("/profile/skills", response_model=list[str])
def get_profile_skills():
    return all_tags(load_profile())
