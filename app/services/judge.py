import asyncio
import logging

from app import config
from app.models import Flag, JudgeVerdict
from app.services.llm import LLMError, complete_structured

logger = logging.getLogger(__name__)


def load_judge_prompt() -> str:
    return (config.PROMPTS_DIR / "judge.md").read_text()


def judge(original: str, suggested: str) -> list[Flag]:
    """Ask Claude which claims in the rewrite the original bullet does not support.

    If the call fails, return one "unverified" flag instead of raising, so one bad
    reply doesn't throw away the other suggestions.
    """
    user = f"Original: {original}\nRewrite: {suggested}"
    try:
        verdict = complete_structured(load_judge_prompt(), user, JudgeVerdict)
    except LLMError as e:
        logger.warning("judge failed, marking rewrite unverified: %s", e)
        return [Flag(kind="unverified", text=f"The judge could not check this rewrite: {e}")]
    return [Flag(kind="unsupported_claim", text=claim) for claim in verdict.unsupported_claims]


async def _judge_all(pairs: list[tuple[str, str]]) -> list[list[Flag]]:
    calls = [asyncio.to_thread(judge, original, suggested) for original, suggested in pairs]
    return await asyncio.gather(*calls)


def judge_all(pairs: list[tuple[str, str]]) -> list[list[Flag]]:
    """Judge every (original, suggested) pair at the same time. Results keep the input order."""
    return asyncio.run(_judge_all(pairs))
