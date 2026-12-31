# Tailor prompt evals

Each run tailors the 10 saved job posts in `evals/jobs/` with one prompt, then the rule checker
and the judge flag anything the original bullet does not support.

- **truthful:** share of rewrites with no flags. Higher is better.
- **useful:** share of rewrites that change more than word order. Higher is better.
- **flags:** what was caught, by kind. Lower is better.

## How to run

Each run costs a few cents (one tailor call per job, one judge call per rewrite).

```
uv run pytest evals --prompt v1
uv run pytest evals --prompt v1
uv run pytest evals --prompt v2
uv run pytest evals --prompt v2
uv run python -m evals.compare evals/runs/*.json
```

Compare only runs made with the same `profile.yaml`: pass those files instead of `*.json`.

Run each prompt at least twice: two runs of the same prompt have differed by 4 points.

## v1 vs v2 (Day 17)

What v2 changes, aimed at the flags v1 got:

- Never copy a skill or category word from the job into a bullet ("backend", "RESTful",
  "testing"). v1 allowed "the job's wording for something the bullet already says", which led
  to borrowed_skill and unknown_skill flags.
- A second example showing a wrong rewrite that borrows the job's words, and the right one.
- A self-check before answering: every skill word must be in the original bullet.
- A push for real changes (lead with what the job cares about, cut what it doesn't), to raise
  the useful score.

Results, 2026-12-31, 2 runs each, same profile and the same 10 job posts:

```
                     v1 (2 runs)   v2 (2 runs)
rewrites                     103           103
truthful                     94%           97%
useful                       71%           94%
borrowed_skill                 2             1
unknown_skill                  6             0
unsupported_claim              3             2
```

Winner: **v2**. It is now `tailor.md`; v1 is kept as `tailor_v1.md`.

Why: useful rose 23 points while two runs of the same prompt differed by 2 to 4, so the gain is
real. Truthful went up too, and unknown_skill dropped to zero in both v2 runs.

Caveat: "useful" only checks that the wording changed, and v2 asks for real changes, so part of
the gain is by design. Read some v2 rewrites before trusting the number alone.

The run from 2026-12-28 is left out: `profile.yaml` changed after it, so it isn't comparable.
