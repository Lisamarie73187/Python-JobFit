from pathlib import Path

from app.models import JobPost, ParsedJob
from app.services.llm import complete_structured

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "parse.md"


def load_parse_prompt() -> str:
    return PROMPT_PATH.read_text()


def parse_job(text: str) -> JobPost:
    """Turn raw job post text into a validated JobPost."""
    parsed = complete_structured(load_parse_prompt(), text, ParsedJob)
    return JobPost(**parsed.model_dump(), raw_text=text)
