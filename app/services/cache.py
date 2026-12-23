import hashlib
import json
import sqlite3
from datetime import UTC, datetime

from pydantic import ValidationError

from app.models import TailorResult


def make_cache_key(system: str, user: str, model: str) -> str:
    """A stable fingerprint of everything that determines Claude's answer."""
    payload = json.dumps({"model": model, "system": system, "user": user})
    return hashlib.sha256(payload.encode()).hexdigest()


def get_cached(conn: sqlite3.Connection, key: str) -> TailorResult | None:
    """Return the stored result for this key, or None if missing or no longer valid."""
    row = conn.execute("SELECT result FROM tailor_cache WHERE key = ?", (key,)).fetchone()
    if row is None:
        return None
    try:
        return TailorResult.model_validate_json(row["result"])
    except ValidationError:
        return None  # stored in an older shape: treat as a miss and let it be replaced


def put_cached(conn: sqlite3.Connection, key: str, result: TailorResult) -> None:
    conn.execute(
        "INSERT OR REPLACE INTO tailor_cache (key, result, created_at) VALUES (?, ?, ?)",
        (key, result.model_dump_json(), datetime.now(UTC).isoformat()),
    )
    conn.commit()
