import logging

from app.models import Bullet, Suggestion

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
