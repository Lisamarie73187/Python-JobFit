import anthropic
import httpx
import pytest

from app.models import ParsedJob
from app.services import llm

REQUEST = httpx.Request("POST", "https://example.com")


@pytest.mark.parametrize(
    ("error", "message"),
    [
        (anthropic.APITimeoutError(request=REQUEST), "too long"),
        (anthropic.APIConnectionError(request=REQUEST), "internet connection"),
    ],
)
def test_sdk_errors_become_readable_llm_errors(monkeypatch, error, message):
    def fail(**kwargs):
        raise error

    monkeypatch.setattr(llm.client.messages, "parse", fail)

    with pytest.raises(llm.LLMError, match=message):
        llm.complete_structured("system", "user", ParsedJob)
