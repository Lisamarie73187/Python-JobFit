from collections.abc import Iterator
from contextlib import contextmanager
from typing import TypeVar

import anthropic
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

client = anthropic.Anthropic()

T = TypeVar("T", bound=BaseModel)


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
    except anthropic.APIConnectionError as e:
        raise LLMError("Could not reach the API. Check your internet connection.") from e
    except anthropic.APIStatusError as e:
        raise LLMError(f"API error {e.status_code}: {e.message}") from e


def _print_usage(response) -> None:
    print(
        f"tokens: {response.usage.input_tokens} in, "
        f"{response.usage.output_tokens} out"
    )


def complete(system: str, user: str) -> str:
    with _llm_errors():
        response = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=1024,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
    _print_usage(response)
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""


def complete_structured(system: str, user: str, output_model: type[T]) -> T:
    """Ask Claude for a reply shaped like output_model and return it validated."""
    with _llm_errors():
        response = client.messages.parse(
            model="claude-haiku-5-5",
            max_tokens=2048,
            system=system,
            messages=[{"role": "user", "content": user}],
            output_format=output_model,
        )
    _print_usage(response)
    if response.parsed_output is None:
        raise LLMError(f"No structured output (stop reason: {response.stop_reason}).")
    return response.parsed_output
