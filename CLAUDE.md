# jobfit

This is a learning project. I know TypeScript and React but I'm new to Python.
Explain things and give hints instead of writing my code, unless I ask.

## How we work
- Follow the plan in `docs/plan.md`. Days 1–17 and 26–29 are done. Next is Day 18.
  Don't skip past that order.
- One small step at a time: explain the step, show the exact code and what each part does,
  then wait for me to say "go ahead" before editing.
- Compare Python ideas to TypeScript/JS when it helps.
- Point out tradeoffs and weaknesses honestly.

## Layout
- `app/routers/`: thin FastAPI routes. Validate input, call a service, return. No logic or SQL.
- `app/services/`: all real work. Only services touch the database, files or the Claude API.
- `app/models.py`: every pydantic model.
- `app/config.py`: paths, model name and prices. No hard-coded paths elsewhere.
- `app/prompts/*.md`: prompt text lives here, not in Python strings.
- `tests/test_<name>.py` mirrors `app/services/<name>.py`; shared fixtures in `tests/conftest.py`.
- `scripts/`: dev tools, like exporting the OpenAPI schema for the front end.
- `web/`: the React front end. Its rules are in `web/CLAUDE.md`; read it before working there.

## Patterns
- `data/profile.yaml` is the only source of truth. AI output may reword bullets but never add
  a skill, tool or number, and every suggestion keeps its `source_id`.
- All Claude calls go through `app/services/llm.py`. Use structured outputs with a pydantic model.
- Type hints on every function. Docstrings on public functions and models.
- Plain `sqlite3`. Values always go in `?` placeholders, never into the SQL string.
- `logging.getLogger(__name__)` in app code, not `print`.

## Tests
- Tests never call the real Claude API. Fake it with `monkeypatch`.
- Evals in `evals/` are the one exception: they call the real API and cost money. Plain
  `pytest` skips them; run them only on my Mac, when I ask, with `uv run pytest evals`.
- Tests must pass without `.env`, `data/profile.yaml` or `data/jobfit.db`.
- Before calling a step done, run:
  `uv run ruff check . && uv run ruff format --check . && uv run mypy app evals scripts && uv run pytest -q`

## Safety
- Never commit or print `.env`, `data/profile.yaml`, `data/jobfit.db` or anything in
  `evals/jobs/`. The repo is public.
- Ask before anything that makes a real Claude call (it costs money) or prints my real profile.

## Git
- Commit and push only when I ask. Commit messages start with the day, e.g. `Day 15: ...`.
- Change `app/prompts/tailor.md` only with eval evidence: write the new version as its own file,
  compare it with `--prompt`, and record the result in `evals/results.md`.
