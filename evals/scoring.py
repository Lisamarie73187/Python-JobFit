"""Scores for an eval run. Plain functions with no Claude calls, so tests cover them for free."""

from collections import Counter
from dataclasses import dataclass, field
from typing import Self

from app.models import DiffedSuggestion

PUNCTUATION = ".,;:!?()\"'"


def words(text: str) -> list[str]:
    """Lowercase words with surrounding punctuation removed, so "React." equals "react"."""
    stripped = (w.strip(PUNCTUATION) for w in text.lower().split())
    return [w for w in stripped if w]


def is_truthful(suggestion: DiffedSuggestion) -> bool:
    """True if no rule or judge flagged anything in the rewrite."""
    return not suggestion.flags


def is_useful(suggestion: DiffedSuggestion) -> bool:
    """True if the rewrite changes more than word order."""
    return Counter(words(suggestion.original)) != Counter(words(suggestion.suggested))


@dataclass
class Score:
    """Counts for one job, or for several jobs added together."""

    suggestions: int = 0
    truthful: int = 0
    useful: int = 0
    flags: Counter[str] = field(default_factory=Counter)

    def __add__(self, other: Self) -> Self:
        return type(self)(
            suggestions=self.suggestions + other.suggestions,
            truthful=self.truthful + other.truthful,
            useful=self.useful + other.useful,
            flags=self.flags + other.flags,
        )

    def rate(self, count: int) -> float | None:
        """count as a share of all suggestions, or None when there were none."""
        return count / self.suggestions if self.suggestions else None


def score(suggestions: list[DiffedSuggestion]) -> Score:
    """Count truthful and useful rewrites, and flags by kind."""
    return Score(
        suggestions=len(suggestions),
        truthful=sum(is_truthful(s) for s in suggestions),
        useful=sum(is_useful(s) for s in suggestions),
        flags=Counter(f.kind for s in suggestions for f in s.flags),
    )


def pct(rate: float | None) -> str:
    """A rate as a whole percent, or "n/a" when there is nothing to rate."""
    return "n/a" if rate is None else f"{rate:.0%}"


def summary_lines(scores: dict[str, Score]) -> list[str]:
    """A plain-text table: one row per job, then a total. Numbers only, no bullet text."""

    def row(name: str, s: Score) -> str:
        flags = ", ".join(f"{kind} {n}" for kind, n in sorted(s.flags.items())) or "-"
        truthful, useful = pct(s.rate(s.truthful)), pct(s.rate(s.useful))
        return f"{name:<14}{s.suggestions:>9}{truthful:>10}{useful:>8}  {flags}"

    header = f"{'job':<14}{'rewrites':>9}{'truthful':>10}{'useful':>8}  flags"
    line = "-" * len(header)
    total = sum(scores.values(), Score())
    return [header, line, *(row(n, s) for n, s in scores.items()), line, row("TOTAL", total)]
