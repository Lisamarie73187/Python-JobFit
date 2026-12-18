import pytest

from app.services.profile import all_tags, load_profile

PROFILE_YAML = """\
roles:
  - company: Test Co
    title: Engineer
    start: "2022-01"
    end: null
    bullets:
      - id: test-1
        text: Built a React dashboard.
        tags: [React]
      - id: test-2
        text: Wrote tests for the React dashboard.
        tags: [React, testing]
skills:
  - name: React
    category: frontend
"""


@pytest.fixture
def profile_path(tmp_path):
    path = tmp_path / "profile.yaml"
    path.write_text(PROFILE_YAML)
    return path


def test_load_profile(profile_path):
    profile = load_profile(profile_path)

    assert len(profile.roles) == 1
    assert profile.roles[0].company == "Test Co"
    assert len(profile.roles[0].bullets) == 2
    assert profile.roles[0].end is None


def test_all_tags_are_unique_and_sorted(profile_path):
    profile = load_profile(profile_path)

    assert all_tags(profile) == ["React", "testing"]
