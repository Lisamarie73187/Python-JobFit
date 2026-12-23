import pytest

from app.models import Suggestion, TailorResult
from app.services.cache import get_cached, make_cache_key, put_cached

RESULT = TailorResult(
    suggestions=[Suggestion(source_id="test-1", original="o", suggested="s", reason="r")]
)


def test_same_inputs_give_the_same_key():
    assert make_cache_key("sys", "user", "m") == make_cache_key("sys", "user", "m")


@pytest.mark.parametrize(
    "other",
    [("sys2", "user", "m"), ("sys", "user2", "m"), ("sys", "user", "m2"), ("sy", "suser", "m")],
)
def test_any_change_gives_a_different_key(other):
    assert make_cache_key("sys", "user", "m") != make_cache_key(*other)


def test_miss_then_hit(conn):
    assert get_cached(conn, "k") is None
    put_cached(conn, "k", RESULT)
    assert get_cached(conn, "k") == RESULT


def test_put_replaces_an_existing_key(conn):
    put_cached(conn, "k", RESULT)
    put_cached(conn, "k", TailorResult(suggestions=[]))
    assert get_cached(conn, "k") == TailorResult(suggestions=[])


def test_unreadable_stored_result_is_a_miss(conn):
    conn.execute("INSERT INTO tailor_cache VALUES ('k', '{\"old\": true}', 'now')")
    conn.commit()
    assert get_cached(conn, "k") is None
