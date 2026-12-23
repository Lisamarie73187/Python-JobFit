from collections.abc import Iterator
from difflib import SequenceMatcher

from app.models import DiffSegment


def iter_diff(original: str, suggested: str) -> Iterator[DiffSegment]:
    """Yield word-level segments describing how original became suggested."""
    old = original.split()
    new = suggested.split()
    matcher = SequenceMatcher(a=old, b=new)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            yield DiffSegment(op="keep", text=" ".join(old[i1:i2]))
            continue
        if i2 > i1:
            yield DiffSegment(op="remove", text=" ".join(old[i1:i2]))
        if j2 > j1:
            yield DiffSegment(op="add", text=" ".join(new[j1:j2]))


def make_diff(original: str, suggested: str) -> list[DiffSegment]:
    return list(iter_diff(original, suggested))
