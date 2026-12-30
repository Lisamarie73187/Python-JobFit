import re

from app.models import JobMatch, Profile, RequirementGroup, RequirementMatch, SavedJob
from app.services.retrieval import normalize

WORD_CHARS = r"\w#+"


def mentions(text: str, phrase: str) -> bool:
    """True if phrase is in text as whole words, where # + . - inside a name count as letters.

    So "C" is not found in "C#", and "Go" is not found in "go-live", but "React." at the end of
    a sentence still counts as "React".
    """
    pattern = rf"(?<![{WORD_CHARS}.-]){re.escape(phrase)}(?![{WORD_CHARS}-]|\.\w)"
    return re.search(pattern, text) is not None


def match_requirement(requirement: str, profile: Profile) -> RequirementMatch:
    """Match one requirement exactly to a bullet tag, a phrase in a bullet, or a skill name."""
    needle = normalize(requirement)
    if not needle:
        return RequirementMatch(requirement=requirement, matched=False)
    for role in profile.roles:
        for bullet in role.bullets:
            tagged = any(normalize(tag) == needle for tag in bullet.tags)
            if tagged or mentions(normalize(bullet.text), needle):
                return RequirementMatch(requirement=requirement, matched=True, source_id=bullet.id)
    if any(normalize(skill.name) == needle for skill in profile.skills):
        return RequirementMatch(requirement=requirement, matched=True)
    return RequirementMatch(requirement=requirement, matched=False)


def match_group(requirements: list[str], profile: Profile) -> RequirementGroup:
    """Match every requirement in a list and count the results."""
    items = [match_requirement(r, profile) for r in requirements]
    matched = sum(item.matched for item in items)
    return RequirementGroup(items=items, matched=matched, missing=len(items) - matched)


def match_job(job: SavedJob, profile: Profile) -> JobMatch:
    """How well your profile covers a job's must-haves and nice-to-haves, using exact words."""
    return JobMatch(
        must_haves=match_group(job.must_haves, profile),
        nice_to_haves=match_group(job.nice_to_haves, profile),
    )
