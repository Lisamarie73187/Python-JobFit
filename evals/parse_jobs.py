"""Parse each job post in evals/jobs/ once and save the result next to it as JSON.

Run with: uv run python -m evals.parse_jobs
Makes one real Claude call for each post that has no .json yet.
"""

import logging
from pathlib import Path

from app.models import ParsedJob
from app.services.parse import parse_job

JOBS_DIR = Path(__file__).parent / "jobs"


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    for txt in sorted(JOBS_DIR.glob("*.txt")):
        out = txt.with_suffix(".json")
        if out.exists():
            print(f"skip   {txt.name} (already parsed)")
            continue
        job = parse_job(txt.read_text())
        parsed = ParsedJob(**job.model_dump(exclude={"raw_text"}))
        out.write_text(parsed.model_dump_json(indent=2))
        print(f"saved  {out.name}: {parsed.title}, {len(parsed.must_haves)} must-haves")


if __name__ == "__main__":
    main()
