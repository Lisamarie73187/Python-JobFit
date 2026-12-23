import pytest

from app.services.diff import make_diff


def ops(original: str, suggested: str) -> list[tuple[str, str]]:
    return [(s.op, s.text) for s in make_diff(original, suggested)]


def test_identical_text_is_one_keep():
    assert ops("Built a dashboard.", "Built a dashboard.") == [("keep", "Built a dashboard.")]


def test_added_word():
    assert ops("Built a dashboard.", "Built a customer dashboard.") == [
        ("keep", "Built a"),
        ("add", "customer"),
        ("keep", "dashboard."),
    ]


def test_replaced_word_is_remove_then_add():
    assert ops("Built a dashboard.", "Delivered a dashboard.") == [
        ("remove", "Built"),
        ("add", "Delivered"),
        ("keep", "a dashboard."),
    ]


def test_empty_sides():
    assert ops("", "a b") == [("add", "a b")]
    assert ops("a b", "") == [("remove", "a b")]
    assert ops("", "") == []


def test_punctuation_counts_as_part_of_the_word():
    # Known tradeoff: "React," and "React" are different words to the diff.
    assert ops("Used React, daily.", "Used React daily.") == [
        ("keep", "Used"),
        ("remove", "React,"),
        ("add", "React"),
        ("keep", "daily."),
    ]


@pytest.mark.parametrize(
    ("original", "suggested"),
    [
        ("Built a dashboard in React.", "Built a customer dashboard in React."),
        ("Collaborated with stakeholders to ship features.", "Shipped features with stakeholders."),
        ("one two three", "three two one"),
    ],
)
def test_segments_rebuild_both_versions(original, suggested):
    segments = make_diff(original, suggested)
    before = " ".join(s.text for s in segments if s.op != "add")
    after = " ".join(s.text for s in segments if s.op != "remove")
    assert before == " ".join(original.split())
    assert after == " ".join(suggested.split())
