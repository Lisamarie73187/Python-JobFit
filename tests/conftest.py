import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services import llm
from app.services.storage import get_connection, get_db, init_db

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


@pytest.fixture(autouse=True)
def no_real_claude_calls(monkeypatch):
    """Fail any test that would send a real, paid request to Claude."""

    def blocked(*args, **kwargs):
        pytest.fail("This test tried to call the real Claude API. Fake it with monkeypatch.")

    monkeypatch.setattr(llm.client, "request", blocked)


@pytest.fixture
def profile_path(tmp_path):
    """A small profile.yaml in a temp folder."""
    path = tmp_path / "profile.yaml"
    path.write_text(PROFILE_YAML)
    return path


@pytest.fixture
def db_path(tmp_path):
    """A fresh, empty jobs database in a temp folder."""
    path = tmp_path / "test.db"
    init_db(path)
    return path


@pytest.fixture
def conn(db_path):
    connection = get_connection(db_path)
    yield connection
    connection.close()


@pytest.fixture
def client(db_path):
    """A test client whose routes use the temp database, never the real one."""

    def override_get_db():
        connection = get_connection(db_path)
        try:
            yield connection
        finally:
            connection.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
