from pathlib import Path

from app.services.parse import parse_job

text = Path("evals/jobs/quo.txt").read_text()

job = parse_job(text)
print(job.model_dump_json(indent=2, exclude={"raw_text"}))
