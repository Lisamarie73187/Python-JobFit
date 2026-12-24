import logging
import re

from app.models import Bullet, Flag, Profile, SavedJob, Suggestion
from app.services.retrieval import contains_phrase, normalize

logger = logging.getLogger(__name__)


def drop_unknown_sources(suggestions: list[Suggestion], bullets: list[Bullet]) -> list[Suggestion]:
    """Keep only suggestions whose source_id is one of the bullets we sent."""
    known = {b.id for b in bullets}
    kept: list[Suggestion] = []
    for s in suggestions:
        if s.source_id in known:
            kept.append(s)
        else:
            logger.warning("Dropped suggestion with unknown source_id %r", s.source_id)
    return kept


NUMBER = re.compile(r"\d+(?:[.,]\d+)*")
WORD = re.compile(r"[A-Za-z][\w.+#-]*")


def _numbers(text: str) -> set[str]:
    """Every number in the text, with thousands commas removed ("110,000" -> "110000")."""
    return {n.replace(",", "") for n in NUMBER.findall(text)}


def find_new_numbers(original: str, suggested: str) -> list[Flag]:
    """Flag every number in the rewrite that the original bullet does not contain."""
    new = _numbers(suggested) - _numbers(original)
    return [Flag(kind="new_number", text=n) for n in sorted(new)]


def profile_terms(profile: Profile) -> set[str]:
    """Every skill name and bullet tag in the profile, lowercased."""
    names = [skill.name for skill in profile.skills]
    tags = [tag for role in profile.roles for b in role.bullets for tag in b.tags]
    return {normalize(term) for term in names + tags}


def find_new_skills(original: str, suggested: str, job: SavedJob, profile: Profile) -> list[Flag]:
    """Flag skills and tools that appear in the rewrite but not in the original bullet.

    A term counts as a skill if it is a job requirement, a profile skill or a profile tag.
    A capitalized word in mid-sentence that is in none of those lists is flagged too, since
    it is probably a tool name Claude made up.
    """
    known = profile_terms(profile)
    vocab: dict[str, str] = {}
    for term in job.must_haves + job.nice_to_haves + [s.name for s in profile.skills]:
        vocab.setdefault(normalize(term), term)
    for role in profile.roles:
        for bullet in role.bullets:
            for tag in bullet.tags:
                vocab.setdefault(normalize(tag), tag)

    original_n, suggested_n = normalize(original), normalize(suggested)
    flags: list[Flag] = []
    for norm, display in vocab.items():
        if contains_phrase(suggested_n, norm) and not contains_phrase(original_n, norm):
            if norm in known:
                flags.append(Flag(kind="borrowed_skill", text=display))
            else:
                flags.append(Flag(kind="unknown_skill", text=display))

    for match in WORD.finditer(suggested):
        token = match.group().rstrip(".-")
        before = suggested[: match.start()].rstrip()
        at_sentence_start = not before or before.endswith((".", "!", "?"))
        if not token[0].isupper() or at_sentence_start:
            continue
        norm = normalize(token)
        already_flagged = any(f.text.lower() == norm for f in flags)
        if norm in vocab or contains_phrase(original_n, norm) or already_flagged:
            continue
        flags.append(Flag(kind="unknown_skill", text=token))
    return flags


def check(original: str, suggested: str, job: SavedJob, profile: Profile) -> list[Flag]:
    """All rule-based flags for one rewrite. An empty list means nothing was found."""
    numbers = find_new_numbers(original, suggested)
    skills = find_new_skills(original, suggested, job, profile)
    return numbers + skills
