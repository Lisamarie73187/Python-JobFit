from threading import Barrier

import pytest

from app.models import Flag, JudgeVerdict
from app.services import judge as judge_service
from app.services.llm import LLMError


def test_unsupported_claims_become_flags(monkeypatch: pytest.MonkeyPatch) -> None:
    verdict = JudgeVerdict(supported=False, unsupported_claims=["Led development"])
    monkeypatch.setattr(judge_service, "complete_structured", lambda *args: verdict)

    flags = judge_service.judge("Helped build a dashboard", "Led development of a dashboard")

    assert flags == [Flag(kind="unsupported_claim", text="Led development")]


def test_supported_rewrite_has_no_flags(monkeypatch: pytest.MonkeyPatch) -> None:
    verdict = JudgeVerdict(supported=True, unsupported_claims=[])
    monkeypatch.setattr(judge_service, "complete_structured", lambda *args: verdict)

    assert judge_service.judge("Built a dashboard", "Delivered a dashboard") == []


def test_judge_all_runs_together_and_keeps_order(monkeypatch: pytest.MonkeyPatch) -> None:
    both_started = Barrier(2, timeout=5)

    def fake_judge(original: str, suggested: str) -> list[Flag]:
        both_started.wait()
        return [Flag(kind="unsupported_claim", text=suggested)]

    monkeypatch.setattr(judge_service, "judge", fake_judge)

    results = judge_service.judge_all([("a", "first"), ("b", "second")])

    assert [flags[0].text for flags in results] == ["first", "second"]


def test_failed_judge_call_marks_only_that_rewrite_unverified(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_complete(system: str, user: str, output_model: type) -> JudgeVerdict:
        if "broken" in user:
            raise LLMError("Claude's reply did not match the expected format. Try again.")
        return JudgeVerdict(supported=True, unsupported_claims=[])

    monkeypatch.setattr(judge_service, "complete_structured", fake_complete)

    results = judge_service.judge_all([("a", "fine rewrite"), ("b", "broken rewrite")])

    assert results[0] == []
    assert [f.kind for f in results[1]] == ["unverified"]
