import asyncio
import json
import time

import pytest

from app import config
from app.models import DiffedSuggestion, Flag, JobPost, Suggestion, TailorResult
from app.services.llm import LLMError
from app.services.profile import load_profile
from app.services.storage import get_job, save_job
from app.services.tailor import load_tailor_prompt, tailor_stream


@pytest.fixture(autouse=True)
def judge_finds_nothing(monkeypatch):
    """By default the fake judge approves every rewrite."""
    monkeypatch.setattr("app.services.tailor.judge_all", lambda pairs: [[] for _ in pairs])
    monkeypatch.setattr("app.services.tailor.judge", lambda original, suggested: [])


def sug(source_id: str) -> Suggestion:
    return Suggestion(source_id=source_id, original="o", suggested="s", reason="r")


def saved_job(conn, must_haves: list[str]) -> int:
    return save_job(conn, JobPost(title="T", company="C", raw_text="x", must_haves=must_haves))


def test_tailor_returns_only_verified_suggestions(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)
    sent = []

    def fake_claude(system, user, output_model):
        sent.append(user)
        return TailorResult(suggestions=[sug("test-1"), sug("made-up")])

    monkeypatch.setattr("app.services.tailor.complete_structured", fake_claude)

    response = client.post("/tailor", json={"job_id": saved_job(conn, ["React"])})

    assert response.status_code == 200
    assert [s["source_id"] for s in response.json()["suggestions"]] == ["test-1"]
    assert response.json()["suggestions"][0]["source_role"] == {
        "company": "Test Co",
        "title": "Engineer",
    }
    assert "test-1" in sent[0]


def test_tailor_skips_claude_when_nothing_matches(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)

    def fail_if_called(*args):
        raise AssertionError("Claude should not be called")

    monkeypatch.setattr("app.services.tailor.complete_structured", fail_if_called)

    response = client.post("/tailor", json={"job_id": saved_job(conn, ["Rust"])})

    assert response.status_code == 200
    assert response.json() == {"suggestions": []}


def test_tailor_unknown_job_is_404(client, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)
    assert client.post("/tailor", json={"job_id": 999}).status_code == 404


def test_tailor_rejects_invalid_job_id(client):
    assert client.post("/tailor", json={"job_id": 0}).status_code == 422
    assert client.post("/tailor", json={"job_id": 10**20}).status_code == 422


def test_tailor_returns_diff_against_the_real_bullet_text(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)

    def fake_claude(system, user, output_model):
        return TailorResult(
            suggestions=[
                Suggestion(
                    source_id="test-1",
                    original="Claude's own (wrong) copy",
                    suggested="Built a React customer dashboard.",
                    reason="r",
                )
            ]
        )

    monkeypatch.setattr("app.services.tailor.complete_structured", fake_claude)

    response = client.post("/tailor", json={"job_id": saved_job(conn, ["React"])})

    item = response.json()["suggestions"][0]
    assert item["original"] == "Built a React dashboard."
    assert [(d["op"], d["text"]) for d in item["diff"]] == [
        ("keep", "Built a React"),
        ("add", "customer"),
        ("keep", "dashboard."),
    ]


def counting_claude(monkeypatch):
    """Replace Claude with a fake that returns a made-up id too, and counts its calls."""
    calls = []

    def fake_claude(system, user, output_model):
        calls.append(user)
        return TailorResult(suggestions=[sug("test-1"), sug("made-up")])

    monkeypatch.setattr("app.services.tailor.complete_structured", fake_claude)
    return calls


def test_repeat_request_is_served_from_the_cache(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)
    calls = counting_claude(monkeypatch)
    job_id = saved_job(conn, ["React"])

    first = client.post("/tailor", json={"job_id": job_id})
    second = client.post("/tailor", json={"job_id": job_id})

    assert len(calls) == 1
    assert second.json() == first.json()
    # The source check still runs on a cache hit, so the made-up id is dropped both times.
    assert [s["source_id"] for s in second.json()["suggestions"]] == ["test-1"]


def test_different_requirements_are_not_a_cache_hit(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)
    calls = counting_claude(monkeypatch)

    client.post("/tailor", json={"job_id": saved_job(conn, ["React"])})
    client.post("/tailor", json={"job_id": saved_job(conn, ["testing"])})

    assert len(calls) == 2


def test_tailor_flags_invented_numbers_and_skills(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)

    def fake_claude(system, user, output_model):
        return TailorResult(
            suggestions=[
                Suggestion(
                    source_id="test-1",
                    original="o",
                    suggested="Built a React GraphQL dashboard for 90 users.",
                    reason="r",
                ),
                Suggestion(
                    source_id="test-2",
                    original="o",
                    suggested="Tested the React dashboard.",
                    reason="r",
                ),
            ]
        )

    monkeypatch.setattr("app.services.tailor.complete_structured", fake_claude)

    job_id = saved_job(conn, ["React", "GraphQL"])
    response = client.post("/tailor", json={"job_id": job_id})

    by_id = {s["source_id"]: s for s in response.json()["suggestions"]}
    assert [(f["kind"], f["text"]) for f in by_id["test-1"]["flags"]] == [
        ("new_number", "90"),
        ("unknown_skill", "GraphQL"),
    ]
    assert by_id["test-2"]["flags"] == []


def test_tailor_adds_judge_flags_after_rule_flags(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)
    rewrite = "Led 90 people building a React dashboard."
    judged = []

    def fake_claude(system, user, output_model):
        return TailorResult(
            suggestions=[
                Suggestion(source_id="test-1", original="o", suggested=rewrite, reason="r")
            ]
        )

    def fake_judge_all(pairs):
        judged.extend(pairs)
        return [[Flag(kind="unsupported_claim", text="Led")]]

    monkeypatch.setattr("app.services.tailor.complete_structured", fake_claude)
    monkeypatch.setattr("app.services.tailor.judge_all", fake_judge_all)

    response = client.post("/tailor", json={"job_id": saved_job(conn, ["React"])})

    flags = response.json()["suggestions"][0]["flags"]
    assert [(f["kind"], f["text"]) for f in flags] == [
        ("new_number", "90"),
        ("unsupported_claim", "Led"),
    ]
    # The judge must see the real bullet from the profile, not Claude's copy of it.
    assert judged == [("Built a React dashboard.", rewrite)]


def collect(conn, profile_path, must_haves: list[str]) -> list[DiffedSuggestion]:
    job = get_job(conn, saved_job(conn, must_haves))
    assert job is not None
    profile = load_profile(profile_path)

    async def run() -> list[DiffedSuggestion]:
        return [s async for s in tailor_stream(job, profile, conn)]

    return asyncio.run(run())


def test_stream_yields_judged_suggestions(conn, profile_path, monkeypatch):
    monkeypatch.setattr(
        "app.services.tailor.complete_structured",
        lambda *args: TailorResult(suggestions=[sug("test-1"), sug("made-up")]),
    )
    monkeypatch.setattr(
        "app.services.tailor.judge",
        lambda original, suggested: [Flag(kind="unsupported_claim", text="x")],
    )

    result = collect(conn, profile_path, ["React"])

    assert [(s.source_id, [f.kind for f in s.flags]) for s in result] == [
        ("test-1", ["unsupported_claim"])
    ]


def test_stream_yields_the_fastest_judged_suggestion_first(conn, profile_path, monkeypatch):
    monkeypatch.setattr(
        "app.services.tailor.complete_structured",
        lambda *args: TailorResult(suggestions=[sug("test-1"), sug("test-2")]),
    )

    def slow_for_test_1(original: str, suggested: str) -> list[Flag]:
        if original.startswith("Built"):
            time.sleep(0.2)
        return []

    monkeypatch.setattr("app.services.tailor.judge", slow_for_test_1)

    result = collect(conn, profile_path, ["React"])

    assert [s.source_id for s in result] == ["test-2", "test-1"]


def test_stream_skips_claude_when_nothing_matches(conn, profile_path, monkeypatch):
    def fail(*args):
        raise AssertionError("Claude should not be called")

    monkeypatch.setattr("app.services.tailor.complete_structured", fail)

    assert collect(conn, profile_path, ["Rust"]) == []


def read_events(body: str) -> list[tuple[str, dict]]:
    events = []
    for block in body.strip().split("\n\n"):
        lines = dict(line.split(": ", 1) for line in block.splitlines())
        events.append((lines["event"], json.loads(lines["data"])))
    return events


def test_stream_route_sends_start_suggestions_then_done(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)
    monkeypatch.setattr(
        "app.services.tailor.complete_structured",
        lambda *args: TailorResult(suggestions=[sug("test-1")]),
    )

    response = client.post("/tailor/stream", json={"job_id": saved_job(conn, ["React"])})

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    events = read_events(response.text)
    assert [name for name, _ in events] == ["start", "suggestion", "done"]
    assert events[0][1] == {"total": 1}
    assert events[1][1]["source_id"] == "test-1"
    assert events[2][1] == {"count": 1}


def test_stream_route_sends_an_error_event_when_claude_fails(
    client, conn, profile_path, monkeypatch
):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)

    def fail(*args):
        raise LLMError("Claude is down")

    monkeypatch.setattr("app.services.tailor.complete_structured", fail)

    response = client.post("/tailor/stream", json={"job_id": saved_job(conn, ["React"])})

    assert read_events(response.text) == [("error", {"detail": "Claude is down"})]


def test_stream_route_unknown_job_is_404(client, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)
    assert client.post("/tailor/stream", json={"job_id": 999}).status_code == 404


def test_every_eval_prompt_version_has_a_file() -> None:
    for name in config.TAILOR_PROMPTS.values():
        assert (config.PROMPTS_DIR / name).is_file(), name


def test_tailor_reads_the_prompt_config_names(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "TAILOR_PROMPT", config.TAILOR_PROMPTS["v2"])
    assert "do not borrow the job's words" in load_tailor_prompt()
