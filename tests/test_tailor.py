from app import config
from app.models import JobPost, Suggestion, TailorResult
from app.services.storage import save_job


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
