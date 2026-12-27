import anthropic
import httpx
import pytest

from app import config
from app.models import JudgeVerdict, ParsedJob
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


def test_invalid_reply_becomes_a_readable_llm_error(monkeypatch):
    def contradict(**kwargs):
        return JudgeVerdict(supported=True, unsupported_claims=["Led development"])

    monkeypatch.setattr(llm.client.messages, "parse", contradict)

    with pytest.raises(llm.LLMError, match="expected format"):
        llm.complete_structured("system", "user", JudgeVerdict)


def test_cost_usd_uses_the_configured_prices():
    assert llm.cost_usd(1_000_000, 0) == pytest.approx(config.INPUT_USD_PER_MTOK)
    assert llm.cost_usd(0, 1_000_000) == pytest.approx(config.OUTPUT_USD_PER_MTOK)
    assert llm.cost_usd(0, 0) == 0
