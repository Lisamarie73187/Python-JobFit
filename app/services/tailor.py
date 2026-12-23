from app import config
from app.models import (
    Bullet,
    DiffedSuggestion,
    DiffedTailorResult,
    Profile,
    SavedJob,
    Suggestion,
    TailorResult,
)
from app.services.checker import drop_unknown_sources
from app.services.diff import make_diff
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


def add_diffs(suggestions: list[Suggestion], bullets: list[Bullet]) -> list[DiffedSuggestion]:
    """Attach a word-level diff to each suggestion, computed against the real bullet text."""
    text_by_id = {b.id: b.text for b in bullets}
    diffed = []
    for s in suggestions:
        original = text_by_id[s.source_id]
        diffed.append(
            DiffedSuggestion(
                source_id=s.source_id,
                original=original,
                suggested=s.suggested,
                reason=s.reason,
                diff=make_diff(original, s.suggested),
            )
        )
    return diffed


def tailor_job(job: SavedJob, profile: Profile) -> DiffedTailorResult:
    """Pick the best bullets, tailor them, drop unverifiable results, and attach diffs."""
    bullets = select_bullets(job, profile)
    if not bullets:
        return DiffedTailorResult(suggestions=[])
    result = tailor_bullets(job, bullets)
    kept = drop_unknown_sources(result.suggestions, bullets)
    return DiffedTailorResult(suggestions=add_diffs(kept, bullets))
