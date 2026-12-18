from pathlib import Path

import yaml
from pydantic import ValidationError

from app import config
from app.models import Profile


class ProfileError(Exception):
    """Raised when profile.yaml is missing or invalid, with a readable message."""


def load_profile(path: Path | None = None) -> Profile:
    """Read profile.yaml and return it as a validated Profile."""
    path = path or config.PROFILE_PATH
    try:
        data = yaml.safe_load(path.read_text())
        return Profile.model_validate(data)
    except FileNotFoundError as e:
        raise ProfileError(
            f"Profile not found at {path}. "
            "Copy data/profile.example.yaml to data/profile.yaml and fill it in."
        ) from e
    except yaml.YAMLError as e:
        raise ProfileError(f"profile.yaml is not valid YAML: {e}") from e
    except ValidationError as e:
        raise ProfileError(f"profile.yaml has the wrong shape: {e}") from e


def all_tags(profile: Profile) -> list[str]:
    """Every unique bullet tag, sorted ignoring case."""
    tags = {tag for role in profile.roles for bullet in role.bullets for tag in bullet.tags}
    return sorted(tags, key=str.lower)
