from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError

from backend.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_database_health_success():
    with patch("backend.main.engine.connect"):
        response = client.get("/health/database")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "database": "connected",
    }


def test_database_health_failure():
    with patch(
        "backend.main.engine.connect",
        side_effect=SQLAlchemyError("Connection failed"),
    ):
        response = client.get("/health/database")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Database unavailable",
    }
