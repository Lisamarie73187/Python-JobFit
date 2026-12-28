"""Eval: run the real tailor and judge on every saved job post.

Run with: uv run pytest evals
Costs money: one tailor call per job, plus one judge call per suggestion.
Needs .env, data/profile.yaml and the parsed posts in evals/jobs/*.json.
"""

from pathlib import Path

import pytest

from app.models import DiffedTailorResult, ParsedJob, Profile, SavedJob
from app.services.profile import load_profile
from app.services.storage import get_connection, init_db
from app.services.tailor import tailor_job

JOB_FILES = sorted((Path(__file__).parent / "jobs").glob("*.json"))

# Filled in by each test, read by pytest_terminal_summary in evals/conftest.py.
RESULTS: dict[str, DiffedTailorResult] = {}


def load_job(path: Path) -> SavedJob:
    """Turn a parsed .json fixture into the SavedJob the tailor expects."""
    parsed = ParsedJob.model_validate_json(path.read_text())
    # The tailor only reads must_haves and nice_to_haves, so the rest are placeholders.
    return SavedJob(**parsed.model_dump(), raw_text="", id=0, created_at="")


@pytest.fixture(scope="session")
def profile() -> Profile:
    return load_profile()


@pytest.mark.parametrize("path", JOB_FILES, ids=lambda p: p.stem)
def test_tailor(path: Path, profile: Profile, tmp_path: Path) -> None:
    db = tmp_path / "eval.db"  # new, empty database per job: nothing comes from the cache
    init_db(db)
    conn = get_connection(db)
    try:
        RESULTS[path.stem] = tailor_job(load_job(path), profile, conn)
    finally:
        conn.close()
