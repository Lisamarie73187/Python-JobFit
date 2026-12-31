"""Compare saved eval runs side by side. Reads evals/runs/*.json only, so it makes no Claude calls.

Run with: uv run python -m evals.compare evals/runs/*.json
"""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from app.models import DiffedTailorResult
from evals.scoring import Score, pct, score

LABEL_WIDTH = 18
COLUMN_WIDTH = 14
BLANK_ROLE = {"company": "", "title": ""}


def load_run(path: Path) -> tuple[str, Score]:
    """One saved run's prompt version and its score over all jobs.

    Runs saved before suggestions had a source_role get a blank one: scoring never reads it.
    """
    run = json.loads(path.read_text())
    for job in run["jobs"].values():
        for suggestion in job["suggestions"]:
            suggestion.setdefault("source_role", BLANK_ROLE)
    results = [DiffedTailorResult.model_validate(r) for r in run["jobs"].values()]
    total = sum((score(r.suggestions) for r in results), Score())
    return run.get("prompt_version", "v1"), total


def compare_lines(runs: list[tuple[str, Score]]) -> list[str]:
    """One column per prompt version; runs of the same version are added together."""
    totals: dict[str, Score] = defaultdict(Score)
    counts: Counter[str] = Counter()
    for version, run_score in runs:
        totals[version] += run_score
        counts[version] += 1
    versions = sorted(totals)
    kinds = sorted({kind for s in totals.values() for kind in s.flags})

    def row(label: str, cells: list[str]) -> str:
        return f"{label:<{LABEL_WIDTH}}" + "".join(f"{c:>{COLUMN_WIDTH}}" for c in cells)

    def runs_label(version: str) -> str:
        return f"{version} ({counts[version]} run{'s' if counts[version] != 1 else ''})"

    header = row("", [runs_label(v) for v in versions])
    return [
        header,
        "-" * len(header),
        row("rewrites", [str(totals[v].suggestions) for v in versions]),
        row("truthful", [pct(totals[v].rate(totals[v].truthful)) for v in versions]),
        row("useful", [pct(totals[v].rate(totals[v].useful)) for v in versions]),
        *(row(kind, [str(totals[v].flags[kind]) for v in versions]) for kind in kinds),
    ]


def main() -> None:
    """Print the comparison for the run files given on the command line."""
    parser = argparse.ArgumentParser(description="Compare saved eval runs by prompt version.")
    parser.add_argument(
        "runs", nargs="+", type=Path, help="saved run files, e.g. evals/runs/*.json"
    )
    args = parser.parse_args()
    paths = [p for p in args.runs if not p.name.startswith("latest")]
    for line in compare_lines([load_run(p) for p in paths]):
        print(line)


if __name__ == "__main__":
    main()
