from app import config
from app.models import JobPost
from app.services.llm import LLMError


def fake_parse(text):
    return JobPost(title="Engineer", company="Acme", must_haves=["React"], raw_text=text)


def test_parse_saves_and_returns_the_job(client, monkeypatch):
    monkeypatch.setattr("app.routers.parse.parse_job", fake_parse)

    response = client.post("/parse", json={"text": "some job post"})

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == 1
    assert body["raw_text"] == "some job post"
    assert client.get("/jobs/1").json()["title"] == "Engineer"


def test_parse_turns_a_claude_failure_into_502(client, monkeypatch):
    def failing_parse(text):
        raise LLMError("Rate limited by the API. Try again in a moment.")

    monkeypatch.setattr("app.routers.parse.parse_job", failing_parse)

    response = client.post("/parse", json={"text": "some job post"})

    assert response.status_code == 502
    assert "Rate limited" in response.json()["detail"]
    assert client.get("/jobs").json() == []  # nothing was saved


def test_parse_rejects_blank_and_oversized_text(client, monkeypatch):
    monkeypatch.setattr("app.routers.parse.parse_job", fake_parse)

    assert client.post("/parse", json={"text": ""}).status_code == 422
    assert client.post("/parse", json={"text": "   \n  "}).status_code == 422
    assert client.post("/parse", json={"text": "x" * 50_001}).status_code == 422


def test_job_list_has_summaries_without_raw_text(client, monkeypatch):
    monkeypatch.setattr("app.routers.parse.parse_job", fake_parse)
    client.post("/parse", json={"text": "some job post"})

    jobs = client.get("/jobs").json()

    assert len(jobs) == 1
    assert "raw_text" not in jobs[0]
    assert jobs[0]["title"] == "Engineer"


def test_unknown_job_is_404(client):
    response = client.get("/jobs/99")

    assert response.status_code == 404
    assert response.json() == {"detail": "Job not found"}


def test_profile_routes(client, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)

    assert client.get("/profile").json()["roles"][0]["company"] == "Test Co"
    assert client.get("/profile/skills").json() == ["React", "testing"]


def test_missing_profile_is_a_readable_500(client, tmp_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", tmp_path / "nope.yaml")

    response = client.get("/profile")

    assert response.status_code == 500
    assert "profile.example.yaml" in response.json()["detail"]
