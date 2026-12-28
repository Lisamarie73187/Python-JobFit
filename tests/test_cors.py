from fastapi.testclient import TestClient

REACT_DEV = "http://localhost:5180"


def test_react_dev_server_is_allowed(client: TestClient) -> None:
    # A browser asks first with OPTIONS (a "preflight") before sending the real request.
    response = client.options(
        "/health",
        headers={"Origin": REACT_DEV, "Access-Control-Request-Method": "GET"},
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == REACT_DEV


def test_other_sites_are_not_allowed(client: TestClient) -> None:
    response = client.get("/health", headers={"Origin": "https://example.com"})

    assert response.status_code == 200  # the server still answers...
    assert "access-control-allow-origin" not in response.headers  # ...but the browser blocks it
