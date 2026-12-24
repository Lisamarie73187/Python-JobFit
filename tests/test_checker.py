import pytest

from app.models import Bullet, Profile, Role, SavedJob, Skill, Suggestion
from app.services.checker import check, drop_unknown_sources, find_new_numbers, profile_terms


def test_drop_unknown_sources_keeps_only_sent_bullets():
    sent = [Bullet(id="a-1", text="t"), Bullet(id="a-2", text="t")]
    suggestions = [
        Suggestion(source_id=i, original="o", suggested="s", reason="r")
        for i in ["a-1", "other", "a-2"]
    ]

    kept = drop_unknown_sources(suggestions, sent)

    assert [s.source_id for s in kept] == ["a-1", "a-2"]


def make_profile() -> Profile:
    bullets = [
        Bullet(id="d-1", text="x", tags=["React", "TypeScript"]),
        Bullet(id="d-2", text="x", tags=["Jest", "testing"]),
    ]
    role = Role(company="Demo", title="Engineer", start="2022", end=None, bullets=bullets)
    skills = [Skill(name="React"), Skill(name="Jest"), Skill(name="Python")]
    return Profile(roles=[role], skills=skills)


def make_job() -> SavedJob:
    return SavedJob(
        id=1,
        title="Frontend Engineer",
        company="Acme",
        location=None,
        remote=True,
        must_haves=["React", "TypeScript", "GraphQL", "testing"],
        nice_to_haves=["design systems"],
        salary=None,
        raw_text="x",
        created_at="2026-01-01T00:00:00+00:00",
    )


def flags(original: str, suggested: str) -> list[tuple[str, str]]:
    return [(f.kind, f.text) for f in check(original, suggested, make_job(), make_profile())]


def test_planted_skill_from_the_job_is_flagged():
    assert flags("Built a React dashboard.", "Built a React and GraphQL dashboard.") == [
        ("unknown_skill", "GraphQL")
    ]


def test_skill_from_elsewhere_in_the_profile_is_borrowed():
    assert flags("Built a React dashboard.", "Built a React dashboard with Python.") == [
        ("borrowed_skill", "Python")
    ]


def test_invented_tool_name_outside_every_list_is_flagged():
    assert flags("Wrote Jest suites.", "Wrote Jest suites and Cypress suites.") == [
        ("unknown_skill", "Cypress")
    ]


def test_skill_already_in_the_original_is_not_flagged():
    assert flags("Built a React dashboard.", "Delivered a React dashboard.") == []


def test_capitalized_verbs_at_sentence_starts_are_not_flagged():
    original = "Led a team. Shipped React apps."
    assert flags(original, "Directed a team. Delivered React apps.") == []


def test_new_number_is_flagged():
    assert flags("Raised coverage from 45% to 75%.", "Raised coverage from 45% to 90%.") == [
        ("new_number", "90")
    ]


def test_numbers_are_compared_without_thousands_commas():
    assert find_new_numbers("Saved $110,000 a year.", "Saved $110000 a year.") == []


def test_dropping_a_number_is_not_flagged():
    assert find_new_numbers("Raised coverage from 45% to 75%.", "Raised coverage to 75%.") == []


def test_clean_reorder_has_no_flags():
    original = "Built a customer dashboard in React and TypeScript used by 40 support agents."
    suggested = "Delivered a React and TypeScript customer dashboard used by 40 support agents."
    assert flags(original, suggested) == []


def test_profile_terms_include_skill_names_and_tags_lowercased():
    assert profile_terms(make_profile()) == {"react", "typescript", "jest", "testing", "python"}


@pytest.mark.parametrize("suggested", ["Built a React dashboard.", "React dashboard built."])
def test_flags_do_not_depend_on_word_order(suggested):
    assert flags("Built a React dashboard.", suggested) == []
