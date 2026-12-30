from app.models import DiffedSuggestion, Flag, SourceRole
from evals.scoring import Score, is_truthful, is_useful, pct, score, summary_lines, words


def make(original: str, suggested: str, flags: list[Flag] | None = None) -> DiffedSuggestion:
    return DiffedSuggestion(
        source_id="demo-1",
        source_role=SourceRole(company="Demo", title="Engineer"),
        original=original,
        suggested=suggested,
        reason="",
        diff=[],
        flags=flags or [],
    )


def test_words_ignores_case_and_surrounding_punctuation() -> None:
    assert words("Used React, Node.js and Jest (45%).") == [
        "used",
        "react",
        "node.js",
        "and",
        "jest",
        "45%",
    ]


def test_reordering_is_not_useful() -> None:
    s = make("Built apps with React and TypeScript.", "Built apps with TypeScript and React.")
    assert not is_useful(s)


def test_unchanged_rewrite_is_not_useful() -> None:
    assert not is_useful(make("Built a dashboard.", "Built a dashboard."))


def test_new_wording_is_useful() -> None:
    s = make("Raised test coverage to 75%.", "Raised unit and integration test coverage to 75%.")
    assert is_useful(s)


def test_flagged_rewrite_is_not_truthful() -> None:
    assert is_truthful(make("a", "b"))
    assert not is_truthful(make("a", "b", [Flag(kind="new_number", text="90")]))


def test_score_counts_truthful_useful_and_flag_kinds() -> None:
    result = score(
        [
            make("Built apps with React.", "Built React apps."),  # useful, truthful
            make("Used React and Jest.", "Used Jest and React."),  # reorder only
            make(
                "Helped build a dashboard.",
                "Led a dashboard used by 90 people.",
                [
                    Flag(kind="unsupported_claim", text="Led"),
                    Flag(kind="new_number", text="90"),
                ],
            ),
        ]
    )

    assert (result.suggestions, result.truthful, result.useful) == (3, 2, 2)
    assert result.flags == {"unsupported_claim": 1, "new_number": 1}
    assert result.rate(result.truthful) == 2 / 3


def test_no_suggestions_has_no_rate() -> None:
    assert score([]).rate(0) is None


def test_scores_add_up_across_jobs() -> None:
    first = score([make("Built apps.", "Built web apps.")])
    second = score([make("a", "b", [Flag(kind="unverified", text="x")])])

    total = sum([first, second], Score())

    assert (total.suggestions, total.truthful, total.useful) == (2, 1, 2)
    assert total.flags == {"unverified": 1}


def test_pct_formats_whole_percent_or_na() -> None:
    assert pct(2 / 3) == "67%"
    assert pct(None) == "n/a"


def test_summary_has_a_row_per_job_and_a_total() -> None:
    lines = summary_lines(
        {
            "quo": score([make("Built apps.", "Built web apps.")]),
            "augment": score([]),
        }
    )

    assert lines[0].split() == ["job", "rewrites", "truthful", "useful", "flags"]
    assert lines[2].split() == ["quo", "1", "100%", "100%", "-"]
    assert lines[3].split() == ["augment", "0", "n/a", "n/a", "-"]
    assert lines[-1].split() == ["TOTAL", "1", "100%", "100%", "-"]
