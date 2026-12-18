from pathlib import Path

import yaml

from app.models import Profile

PROFILE_PATH = Path(__file__).parent.parent.parent / "data" / "profile.yaml"


def load_profile(path: Path = PROFILE_PATH) -> Profile:
    """Read profile.yaml and return it as a validated Profile."""
    data = yaml.safe_load(path.read_text())
    return Profile.model_validate(data)


def all_tags(profile: Profile) -> list[str]:
    """Every unique bullet tag, sorted ignoring case."""
    tags = {tag for role in profile.roles for bullet in role.bullets for tag in bullet.tags}
    return sorted(tags, key=str.lower)
