import json
from pathlib import Path

from app.models import DiffedSuggestion, Flag, SourceRole
from evals.compare import compare_lines, load_run
from evals.scoring import Score


def make(flags: list[Flag] | None = None) -> DiffedSuggestion:
    return DiffedSuggestion(
        source_id="demo-1",
        source_role=SourceRole(company="Demo", title="Engineer"),
        original="Built a dashboard.",
        suggested="Built a React dashboard.",
        reason="",
        diff=[],
        flags=flags or [],
    )


def write_run(path: Path, suggestions: list[DiffedSuggestion], version: str | None) -> Path:
    run: dict[str, object] = {
        "jobs": {"demo": {"suggestions": [s.model_dump() for s in suggestions]}}
    }
    if version is not None:
        run["prompt_version"] = version
    path.write_text(json.dumps(run))
    return path


def test_load_run_reads_version_and_scores(tmp_path: Path) -> None:
    flag = Flag(kind="borrowed_skill", text="React")
    version, s = load_run(write_run(tmp_path / "a.json", [make(), make([flag])], "v2"))
    assert version == "v2"
    assert (s.suggestions, s.truthful, s.flags["borrowed_skill"]) == (2, 1, 1)


def test_run_without_version_counts_as_v1(tmp_path: Path) -> None:
    version, _ = load_run(write_run(tmp_path / "old.json", [make()], None))
    assert version == "v1"


def test_compare_adds_runs_of_the_same_version() -> None:
    lines = compare_lines(
        [
            ("v1", Score(suggestions=2, truthful=1, useful=2)),
            ("v1", Score(suggestions=2, truthful=2, useful=1)),
            ("v2", Score(suggestions=1, truthful=1, useful=1)),
        ]
    )
    assert "v1 (2 runs)" in lines[0] and "v2 (1 run)" in lines[0]
    assert lines[2].split() == ["rewrites", "4", "1"]
    assert lines[3].split() == ["truthful", "75%", "100%"]
    assert lines[4].split() == ["useful", "75%", "100%"]


def test_compare_shows_every_flag_kind_with_zeros() -> None:
    from collections import Counter

    lines = compare_lines(
        [
            ("v1", Score(suggestions=1, flags=Counter({"unknown_skill": 2}))),
            ("v2", Score(suggestions=1)),
        ]
    )
    assert lines[-1].split() == ["unknown_skill", "2", "0"]


def test_run_saved_before_source_role_still_loads(tmp_path: Path) -> None:
    suggestion = make().model_dump()
    del suggestion["source_role"]
    path = tmp_path / "old.json"
    path.write_text(json.dumps({"jobs": {"demo": {"suggestions": [suggestion]}}}))
    _, s = load_run(path)
    assert s.suggestions == 1
