"""Pytest hooks for the evals."""

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

from app import config
from app.models import DiffedTailorResult
from evals.scoring import score, summary_lines

RUNS_DIR = Path(__file__).parent / "runs"


def save_run(results: dict[str, DiffedTailorResult]) -> Path:
    """Write every rewrite and its flags to evals/runs/, so a run can be read later for free."""
    prompt = (config.PROMPTS_DIR / "tailor.md").read_text()
    run_at = datetime.now(UTC).isoformat(timespec="seconds")
    run = {
        "run_at": run_at,
        "model": config.MODEL,
        "tailor_prompt_sha": hashlib.sha256(prompt.encode()).hexdigest()[:12],
        "jobs": {name: r.model_dump() for name, r in results.items()},
    }
    RUNS_DIR.mkdir(exist_ok=True)
    text = json.dumps(run, indent=2)
    path = RUNS_DIR / f"{run_at.replace(':', '-')}.json"
    path.write_text(text)
    (RUNS_DIR / "latest.json").write_text(text)
    return path


def pytest_terminal_summary(terminalreporter: pytest.TerminalReporter) -> None:
    """After all jobs have run, print the score table and save the details."""
    from evals.test_tailor import RESULTS  # imported here, after pytest has loaded the module

    terminalreporter.section("eval scores")
    for line in summary_lines({name: score(r.suggestions) for name, r in RESULTS.items()}):
        terminalreporter.write_line(line)
    if RESULTS:
        terminalreporter.write_line(f"\nDetails saved to {save_run(RESULTS)}")
