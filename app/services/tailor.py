from app import config
from app.models import Bullet, Profile, SavedJob, TailorResult
from app.services.checker import drop_unknown_sources
from app.services.llm import complete_structured
from app.services.retrieval import select_bullets


def load_tailor_prompt() -> str:
    return (config.PROMPTS_DIR / "tailor.md").read_text()


def build_user_message(job: SavedJob, bullets: list[Bullet]) -> str:
    requirements = ", ".join(job.must_haves)
    lines = [f"- id: {b.id}\n  text: {b.text}" for b in bullets]
    return f"Job requirements: {requirements}\n\nBullets:\n" + "\n".join(lines)


def tailor_bullets(job: SavedJob, bullets: list[Bullet]) -> TailorResult:
    """Ask Claude to rewrite the given bullets for this job."""
    return complete_structured(load_tailor_prompt(), build_user_message(job, bullets), TailorResult)


def tailor_job(job: SavedJob, profile: Profile) -> TailorResult:
    """Pick the best bullets for the job, tailor them, and drop unverifiable results."""
    bullets = select_bullets(job, profile)
    if not bullets:
        return TailorResult(suggestions=[])
    result = tailor_bullets(job, bullets)
    return TailorResult(suggestions=drop_unknown_sources(result.suggestions, bullets))
