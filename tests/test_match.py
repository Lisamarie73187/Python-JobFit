from app import config
from app.models import Bullet, JobPost, Profile, Role, Skill
from app.services.match import match_group, match_requirement
from app.services.storage import save_job

PROFILE = Profile(
    roles=[
        Role(
            company="Acme",
            title="Engineer",
            start="2022-01",
            bullets=[
                Bullet(id="a-1", text="Built dashboards with GraphQL.", tags=["React"]),
                Bullet(id="a-2", text="Wrote tests before the go-live.", tags=["testing"]),
                Bullet(id="a-3", text="Rebuilt the Node.js API.", tags=[]),
            ],
        )
    ],
    skills=[Skill(name="TypeScript", category="frontend"), Skill(name="C#", category="backend")],
)


def test_requirement_found_in_bullet_text():
    result = match_requirement("graphql", PROFILE)
    assert (result.matched, result.source_id) == (True, "a-1")


def test_requirement_found_in_bullet_tag():
    result = match_requirement("Testing", PROFILE)
    assert (result.matched, result.source_id) == (True, "a-2")


def test_names_with_dots_match_at_the_end_of_a_sentence():
    result = match_requirement("Node.js", PROFILE)
    assert (result.matched, result.source_id) == (True, "a-3")


def test_partial_names_do_not_match():
    assert not match_requirement("unit testing", PROFILE).matched
    assert not match_requirement("React Native", PROFILE).matched
    assert not match_requirement("C", PROFILE).matched
    assert not match_requirement("Go", PROFILE).matched
    assert not match_requirement("Node", PROFILE).matched


def test_requirement_found_only_in_skills_has_no_source():
    result = match_requirement("TypeScript", PROFILE)
    assert (result.matched, result.source_id) == (True, None)


def test_unknown_and_blank_requirements_are_missing():
    assert not match_requirement("Kubernetes", PROFILE).matched
    assert not match_requirement("   ", PROFILE).matched


def test_group_counts_matched_and_missing():
    group = match_group(["React", "Kubernetes", "GraphQL"], PROFILE)
    assert (group.matched, group.missing) == (2, 1)
    assert [i.requirement for i in group.items] == ["React", "Kubernetes", "GraphQL"]


def test_match_route(client, conn, profile_path, monkeypatch):
    monkeypatch.setattr(config, "PROFILE_PATH", profile_path)
    job_id = save_job(
        conn,
        JobPost(title="T", company="C", raw_text="x", must_haves=["React", "Go"], nice_to_haves=[]),
    )

    response = client.get(f"/jobs/{job_id}/match")

    assert response.status_code == 200
    body = response.json()
    assert (body["must_haves"]["matched"], body["must_haves"]["missing"]) == (1, 1)
    assert body["nice_to_haves"] == {"items": [], "matched": 0, "missing": 0}


def test_match_route_unknown_job_is_404(client):
    assert client.get("/jobs/999/match").status_code == 404
