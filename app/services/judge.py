from app import config
from app.models import Flag, JudgeVerdict
from app.services.llm import complete_structured


def load_judge_prompt() -> str:
    return (config.PROMPTS_DIR / "judge.md").read_text()


def judge(original: str, suggested: str) -> list[Flag]:
    """Ask Claude which claims in the rewrite the original bullet does not support."""
    user = f"Original: {original}\nRewrite: {suggested}"
    verdict = complete_structured(load_judge_prompt(), user, JudgeVerdict)
    return [Flag(kind="unsupported_claim", text=claim) for claim in verdict.unsupported_claims]
