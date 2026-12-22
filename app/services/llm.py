import logging
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

import anthropic
from pydantic import BaseModel

from app import config

logger = logging.getLogger(__name__)

client = anthropic.Anthropic(timeout=30.0, max_retries=1)


class LLMError(Exception):
    """Raised when a call to Claude fails, with a readable message."""


@contextmanager
def _llm_errors() -> Iterator[None]:
    """Turn the SDK's errors into an LLMError with a readable message."""
    try:
        yield
    except anthropic.AuthenticationError as e:
        raise LLMError("Invalid API key. Check ANTHROPIC_API_KEY in .env.") from e
    except anthropic.RateLimitError as e:
        raise LLMError("Rate limited by the API. Try again in a moment.") from e
    except anthropic.APITimeoutError as e:
        raise LLMError("The API took too long to respond. Try again.") from e
    except anthropic.APIConnectionError as e:
        raise LLMError("Could not reach the API. Check your internet connection.") from e
    except anthropic.APIStatusError as e:
        raise LLMError(f"API error {e.status_code}: {e.message}") from e


def _log_usage(response: Any) -> None:
    logger.info(
        "tokens: %s in, %s out",
        response.usage.input_tokens,
        response.usage.output_tokens,
    )


def complete(system: str, user: str) -> str:
    with _llm_errors():
        response = client.messages.create(
            model=config.MODEL,
            max_tokens=1024,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
    _log_usage(response)
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""


def complete_structured[T: BaseModel](system: str, user: str, output_model: type[T]) -> T:
    """Ask Claude for a reply shaped like output_model and return it validated."""
    with _llm_errors():
        response = client.messages.parse(
            model=config.MODEL,
            max_tokens=2048,
            system=system,
            messages=[{"role": "user", "content": user}],
            output_format=output_model,
        )
    _log_usage(response)
    if response.parsed_output is None:
        raise LLMError(f"No structured output (stop reason: {response.stop_reason}).")
    return response.parsed_output
