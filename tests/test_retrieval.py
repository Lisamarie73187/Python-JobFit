from app.models import Bullet, Profile, Role, SavedJob
from app.services.retrieval import normalize, score_bullet, select_bullets, tag_matches


def make_job(must_haves: list[str]) -> SavedJob:
    return SavedJob(
        id=1, created_at="now", title="T", company="C", raw_text="x", must_haves=must_haves
    )


def bullet(id: str, tags: list[str]) -> Bullet:
    return Bullet(id=id, text="t", tags=tags)


def test_normalize():
    assert normalize("  3+ Years   React ") == "3+ years react"


def test_tag_matches_whole_words_both_ways():
    assert tag_matches("react", ["3+ years React"])
    assert tag_matches("React Native", ["React"])
    assert not tag_matches("javascript", ["Java"])
    assert not tag_matches("automation", ["React"])


def test_score_counts_each_must_have_once():
    b = bullet("x", ["testing", "unit testing", "integration testing"])
    assert score_bullet(b, ["unit testing", "integration testing"]) == 2


def test_select_bullets_ranks_drops_zeros_and_limits():
    profile = Profile(
        roles=[
            Role(
                company="New",
                title="x",
                start="2025-01",
                bullets=[
                    bullet("n1", ["react"]),
                    bullet("n2", ["react", "typescript"]),
                    bullet("n3", ["lunch"]),
                ],
            ),
            Role(company="Old", title="x", start="2020-01", bullets=[bullet("o1", ["react"])]),
        ],
        skills=[],
    )
    job = make_job(["React", "TypeScript"])

    assert [b.id for b in select_bullets(job, profile)] == ["n2", "n1", "o1"]
    assert [b.id for b in select_bullets(job, profile, k=1)] == ["n2"]
    assert select_bullets(make_job(["Rust"]), profile) == []
