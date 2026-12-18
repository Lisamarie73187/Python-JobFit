from app import config
from app.models import JobPost, ParsedJob
from app.services.llm import complete_structured


def load_parse_prompt() -> str:
    return (config.PROMPTS_DIR / "parse.md").read_text()


def parse_job(text: str) -> JobPost:
    """Turn raw job post text into a validated JobPost."""
    parsed = complete_structured(load_parse_prompt(), text, ParsedJob)
    return JobPost(**parsed.model_dump(), raw_text=text)
