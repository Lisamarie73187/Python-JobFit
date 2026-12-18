from app import config
from app.models import Bullet, SavedJob, TailorResult
from app.services.llm import complete_structured


def load_tailor_prompt() -> str:
    return (config.PROMPTS_DIR / "tailor.md").read_text()


def build_user_message(job: SavedJob, bullets: list[Bullet]) -> str:
    requirements = ", ".join(job.must_haves)
    lines = [f"- id: {b.id}\n  text: {b.text}" for b in bullets]
    return f"Job requirements: {requirements}\n\nBullets:\n" + "\n".join(lines)


def tailor_bullets(job: SavedJob, bullets: list[Bullet]) -> TailorResult:
    """Ask Claude to rewrite the given bullets for this job."""
    return complete_structured(load_tailor_prompt(), build_user_message(job, bullets), TailorResult)
