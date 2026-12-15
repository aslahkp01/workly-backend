from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError

from app.database import get_db
from app.main import app

client = TestClient(app)


def test_readiness_check_success():
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_readiness_check_database_unavailable():
    class BrokenSession:
        def execute(self, *args, **kwargs):
            raise SQLAlchemyError("db down")

    def override_get_db():
        yield BrokenSession()

    app.dependency_overrides[get_db] = override_get_db
    try:
        response = client.get("/ready")
        assert response.status_code == 503
        data = response.json()
        assert data["code"] == "database_unavailable"
        assert data["request_id"].startswith("req_")
    finally:
        app.dependency_overrides.clear()