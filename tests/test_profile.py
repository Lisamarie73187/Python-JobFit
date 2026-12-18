import pytest

from app.services.profile import ProfileError, all_tags, load_profile


def test_load_profile(profile_path):
    profile = load_profile(profile_path)

    assert len(profile.roles) == 1
    assert profile.roles[0].company == "Test Co"
    assert len(profile.roles[0].bullets) == 2
    assert profile.roles[0].end is None


def test_all_tags_are_unique_and_sorted(profile_path):
    profile = load_profile(profile_path)

    assert all_tags(profile) == ["React", "testing"]


def test_missing_profile_gives_a_readable_error(tmp_path):
    with pytest.raises(ProfileError, match="profile.example.yaml"):
        load_profile(tmp_path / "nope.yaml")


def test_invalid_profile_gives_a_readable_error(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text("roles:\n  - company: Acme\n")  # missing title and start

    with pytest.raises(ProfileError, match="wrong shape"):
        load_profile(bad)
