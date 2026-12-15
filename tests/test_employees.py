from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "OK"}


def test_create_employee_trims_whitespace():
    response = client.post(
        "/employees",
        json={"name": "  Maya Joseph  ", "department": "  HR ", "is_active": True},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Maya Joseph"
    assert data["department"] == "HR"
    assert data["is_active"] is True
    assert isinstance(data["id"], int)

def test_list_employees():
    response = client.get("/employees")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2
    assert all("is_active" in emp for emp in data)


def test_get_employee_success():
    response = client.get("/employees/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_employee_not_found():
    response = client.get("/employees/999")
    assert response.status_code == 404
    data = response.json()
    assert data["code"] == "employee_not_found"
    assert data["detail"] == "Employee not found."
    assert data["request_id"].startswith("req_")


def test_create_employee_rejects_blank_name():
    response = client.post(
        "/employees",
        json={"name": "   ", "department": "HR"},
    )
    assert response.status_code == 422
    data = response.json()
    assert data["code"] == "validation_error"
    assert data["request_id"].startswith("req_")
    assert len(data["field_errors"]) >= 1


def test_create_employee_rejects_unexpected_keys():
    misspelled = client.post(
        "/employees",
        json={"name": "Maya", "department": "HR", "is_Active": True},
    )
    assert misspelled.status_code == 422

    with_id = client.post(
        "/employees",
        json={"id": 99, "name": "Maya", "department": "HR"},
    )
    assert with_id.status_code == 422
