import pytest

from app.models import Flag, JudgeVerdict
from app.services import judge as judge_service


def test_unsupported_claims_become_flags(monkeypatch: pytest.MonkeyPatch) -> None:
    verdict = JudgeVerdict(supported=False, unsupported_claims=["Led development"])
    monkeypatch.setattr(judge_service, "complete_structured", lambda *args: verdict)

    flags = judge_service.judge("Helped build a dashboard", "Led development of a dashboard")

    assert flags == [Flag(kind="unsupported_claim", text="Led development")]


def test_supported_rewrite_has_no_flags(monkeypatch: pytest.MonkeyPatch) -> None:
    verdict = JudgeVerdict(supported=True, unsupported_claims=[])
    monkeypatch.setattr(judge_service, "complete_structured", lambda *args: verdict)

    assert judge_service.judge("Built a dashboard", "Delivered a dashboard") == []
