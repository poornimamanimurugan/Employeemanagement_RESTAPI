
import pytest

from fastapi.testclient import TestClient

from app.main import app
from app import database, auth


@pytest.fixture
def client(tmp_path, monkeypatch):

    # Use a separate temporary database for tests
    test_database = tmp_path / "test_employees.db"

    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        str(test_database)
    )

    monkeypatch.setattr(
        auth,
        "API_KEY",
        "test-secret-key"
    )

    with TestClient(app) as test_client:
        yield test_client


HEADERS = {
    "X-API-Key": "test-secret-key"
}


# ----------------------------------
# TEST 1: CREATE EMPLOYEE
# ----------------------------------

def test_create_employee(client):

    response = client.post(
        "/employees/",
        headers=HEADERS,
        json={
            "full_name": "Arun Kumar",
            "email": "arun@example.com",
            "department": "IT",
            "designation": "Python Developer",
            "salary": 7500
        }
    )

    assert response.status_code == 201

    assert response.json()["full_name"] == "Arun Kumar"


# ----------------------------------
# TEST 2: GET ALL EMPLOYEES
# ----------------------------------

def test_get_employees(client):

    response = client.get(
        "/employees/",
        headers=HEADERS
    )

    assert response.status_code == 200

    assert response.json() == []


# ----------------------------------
# TEST 3: INVALID EMPLOYEE DATA
# ----------------------------------

def test_invalid_employee(client):

    response = client.post(
        "/employees/",
        headers=HEADERS,
        json={
            "full_name": "A",
            "email": "wrong-email",
            "department": "IT",
            "designation": "Developer",
            "salary": -500
        }
    )

    assert response.status_code == 422


# ----------------------------------
# TEST 4: DUPLICATE EMAIL
# ----------------------------------

def test_duplicate_email(client):

    employee = {
        "full_name": "Arun Kumar",
        "email": "arun@example.com",
        "department": "IT",
        "designation": "Developer",
        "salary": 7500
    }

    first = client.post(
        "/employees/",
        headers=HEADERS,
        json=employee
    )

    second = client.post(
        "/employees/",
        headers=HEADERS,
        json=employee
    )

    assert first.status_code == 201
    assert second.status_code == 409


# ----------------------------------
# TEST 5: INVALID API KEY
# ----------------------------------

def test_invalid_api_key(client):

    response = client.get(
        "/employees/",
        headers={
            "X-API-Key": "wrong-key"
        }
    )

    assert response.status_code == 401


# ----------------------------------
# TEST 6: DELETE NON-EXISTENT EMPLOYEE
# ----------------------------------

def test_employee_not_found(client):

    response = client.get(
        "/employees/999",
        headers=HEADERS
    )

    assert response.status_code == 404
