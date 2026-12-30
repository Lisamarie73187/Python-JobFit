import pytest

from app import config
from app.models import Flag, JobPost, Suggestion, TailorResult
from app.services.storage import save_job


@pytest.fixture(autouse=True)
def judge_finds_nothing(monkeypatch):
    """By default the fake judge approves every rewrite."""
    monkeypatch.setattr("app.services.tailor.judge_all", lambda pairs: [[] for _ in pairs])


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
