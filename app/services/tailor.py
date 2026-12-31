import asyncio
import logging
import sqlite3
from collections.abc import AsyncIterator

from app import config
from app.models import (
    Bullet,
    DiffedSuggestion,
    DiffedTailorResult,
    ErrorResponse,
    Profile,
    SavedJob,
    SourceRole,
    Suggestion,
    TailorDoneEvent,
    TailorResult,
    TailorStartEvent,
)
from app.services.cache import get_cached, make_cache_key, put_cached
from app.services.checker import check, drop_unknown_sources
from app.services.diff import make_diff
from app.services.judge import judge, judge_all
from app.services.llm import LLMError, complete_structured
from app.services.retrieval import select_bullets
from app.services.sse import sse

logger = logging.getLogger(__name__)


def load_tailor_prompt() -> str:
    """The tailor's system prompt, from the file named by config.TAILOR_PROMPT."""
    return (config.PROMPTS_DIR / config.TAILOR_PROMPT).read_text()


def build_user_message(job: SavedJob, bullets: list[Bullet]) -> str:
    requirements = ", ".join(job.must_haves)
    lines = [f"- id: {b.id}\n  text: {b.text}" for b in bullets]
    return f"Job requirements: {requirements}\n\nBullets:\n" + "\n".join(lines)


def tailor_bullets(job: SavedJob, bullets: list[Bullet], conn: sqlite3.Connection) -> TailorResult:
    """Get Claude's rewrites for these bullets, from the cache when the input is unchanged."""
    system = load_tailor_prompt()
    user = build_user_message(job, bullets)
    key = make_cache_key(system, user, config.MODEL)
    cached = get_cached(conn, key)
    if cached is not None:
        logger.info("tailor cache hit %s", key[:8])
        return cached
    logger.info("tailor cache miss %s", key[:8])
    result = complete_structured(system, user, TailorResult)
    put_cached(conn, key, result)
    return result


def roles_by_bullet(profile: Profile) -> dict[str, SourceRole]:
    """Map each bullet id to the role it sits under."""
    return {
        b.id: SourceRole(company=r.company, title=r.title) for r in profile.roles for b in r.bullets
    }


def add_diffs(
    suggestions: list[Suggestion], bullets: list[Bullet], job: SavedJob, profile: Profile
) -> list[DiffedSuggestion]:
    """Attach a diff and rule flags to each suggestion, computed against the real bullet text."""
    text_by_id = {b.id: b.text for b in bullets}
    roles = roles_by_bullet(profile)
    diffed = []
    for s in suggestions:
        original = text_by_id[s.source_id]
        diffed.append(
            DiffedSuggestion(
                source_id=s.source_id,
                source_role=roles[s.source_id],
                original=original,
                suggested=s.suggested,
                reason=s.reason,
                diff=make_diff(original, s.suggested),
                flags=check(original, s.suggested, job, profile),
            )
        )
    return diffed


def add_judge_flags(suggestions: list[DiffedSuggestion]) -> list[DiffedSuggestion]:
    """Add the judge's flags after the rule flags already on each suggestion."""
    claims = judge_all([(s.original, s.suggested) for s in suggestions])
    return [
        s.model_copy(update={"flags": s.flags + found})
        for s, found in zip(suggestions, claims, strict=True)
    ]


def tailor_job(job: SavedJob, profile: Profile, conn: sqlite3.Connection) -> DiffedTailorResult:
    """Pick the best bullets, tailor them, drop unverifiable results, attach diffs and flags."""
    bullets = select_bullets(job, profile)
    if not bullets:
        return DiffedTailorResult(suggestions=[])
    result = tailor_bullets(job, bullets, conn)
    kept = drop_unknown_sources(result.suggestions, bullets)
    diffed = add_diffs(kept, bullets, job, profile)
    return DiffedTailorResult(suggestions=add_judge_flags(diffed))


async def prepare_suggestions(
    job: SavedJob, profile: Profile, conn: sqlite3.Connection
) -> list[DiffedSuggestion]:
    """Pick bullets, get Claude's rewrites (cached), drop unknown sources and add diffs."""
    bullets = select_bullets(job, profile)
    if not bullets:
        return []
    result = await asyncio.to_thread(tailor_bullets, job, bullets, conn)
    kept = drop_unknown_sources(result.suggestions, bullets)
    return add_diffs(kept, bullets, job, profile)


async def judge_as_completed(
    diffed: list[DiffedSuggestion],
) -> AsyncIterator[DiffedSuggestion]:
    """Judge every suggestion at once and yield each one as soon as its check finishes."""

    async def checked(s: DiffedSuggestion) -> DiffedSuggestion:
        found = await asyncio.to_thread(judge, s.original, s.suggested)
        return s.model_copy(update={"flags": s.flags + found})

    for next_done in asyncio.as_completed([checked(s) for s in diffed]):
        yield await next_done


async def tailor_stream(
    job: SavedJob, profile: Profile, conn: sqlite3.Connection
) -> AsyncIterator[DiffedSuggestion]:
    """Yield each tailored suggestion as soon as its judge check finishes."""
    diffed = await prepare_suggestions(job, profile, conn)
    async for s in judge_as_completed(diffed):
        yield s


async def tailor_events(
    job: SavedJob, profile: Profile, conn: sqlite3.Connection
) -> AsyncIterator[str]:
    """The SSE text for POST /tailor/stream: start, one suggestion per card, then done."""
    try:
        diffed = await prepare_suggestions(job, profile, conn)
    except LLMError as e:
        logger.warning("tailor stream failed: %s", e)
        yield sse("error", ErrorResponse(detail=str(e)))
        return
    yield sse("start", TailorStartEvent(total=len(diffed)))
    async for s in judge_as_completed(diffed):
        yield sse("suggestion", s)
    yield sse("done", TailorDoneEvent(count=len(diffed)))
