from app.models import Bullet, Suggestion
from app.services.checker import drop_unknown_sources


def test_drop_unknown_sources_keeps_only_sent_bullets():
    sent = [Bullet(id="a-1", text="t"), Bullet(id="a-2", text="t")]
    suggestions = [
        Suggestion(source_id=i, original="o", suggested="s", reason="r")
        for i in ["a-1", "other", "a-2"]
    ]

    kept = drop_unknown_sources(suggestions, sent)

    assert [s.source_id for s in kept] == ["a-1", "a-2"]
