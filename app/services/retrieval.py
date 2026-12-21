import re

from app.models import Bullet, Profile, SavedJob


def normalize(text: str) -> str:
    """Lowercase and collapse whitespace so strings can be compared."""
    return " ".join(text.lower().split())


def contains_phrase(text: str, phrase: str) -> bool:
    """True if phrase appears in text as whole words."""
    return re.search(rf"(?<!\w){re.escape(phrase)}(?!\w)", text) is not None


def tag_matches(tag: str, must_haves: list[str]) -> bool:
    """True if the tag and any must-have contain one another as whole words."""
    tag = normalize(tag)
    return any(
        contains_phrase(m, tag) or contains_phrase(tag, m) for m in map(normalize, must_haves)
    )


def score_bullet(bullet: Bullet, must_haves: list[str]) -> int:
    """How many of the job's must-haves this bullet covers."""
    return sum(any(tag_matches(tag, [m]) for tag in bullet.tags) for m in must_haves)


def select_bullets(job: SavedJob, profile: Profile, k: int = 8) -> list[Bullet]:
    """The k bullets from the profile that best match the job's must-haves."""
    bullets = [b for role in profile.roles for b in role.bullets]
    scored = [(score_bullet(b, job.must_haves), b) for b in bullets]
    scored = [(score, b) for score, b in scored if score > 0]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [b for _, b in scored[:k]]
