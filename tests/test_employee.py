def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the Employee Management API"
    }


def test_create_employee(client):
    employee_data = {
        "name": "Prem",
        "email": "prem@example.com",
        "department": "IT",
        "salary": 50000
    }

    response = client.post("/employees", json=employee_data)

    assert response.status_code == 201

    result = response.json()

    assert result["id"] == 1
    assert result["name"] == "Prem"
    assert result["email"] == "prem@example.com"
    assert result["department"] == "IT"
    assert result["salary"] == 50000


def test_get_all_employees(client):
    response = client.get("/employees")

    assert response.status_code == 200
    assert response.json() == []


def test_get_employee_by_id(client):
    employee_data = {
        "name": "Prem",
        "email": "prem@example.com",
        "department": "IT",
        "salary": 50000
    }

    create_response = client.post(
        "/employees",
        json=employee_data
    )

    employee_id = create_response.json()["id"]

    response = client.get(f"/employees/{employee_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Prem"


def test_update_employee(client):
    employee_data = {
        "name": "Prem",
        "email": "prem@example.com",
        "department": "IT",
        "salary": 50000
    }

    create_response = client.post(
        "/employees",
        json=employee_data
    )

    employee_id = create_response.json()["id"]

    updated_data = {
        "name": "Prem Kumar",
        "email": "prem@example.com",
        "department": "Engineering",
        "salary": 65000
    }

    response = client.put(
        f"/employees/{employee_id}",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["department"] == "Engineering"
    assert response.json()["salary"] == 65000


def test_delete_employee(client):
    employee_data = {
        "name": "Prem",
        "email": "prem@example.com",
        "department": "IT",
        "salary": 50000
    }

    create_response = client.post(
        "/employees",
        json=employee_data
    )

    employee_id = create_response.json()["id"]

    response = client.delete(f"/employees/{employee_id}")

    assert response.status_code == 204

    get_response = client.get(f"/employees/{employee_id}")

    assert get_response.status_code == 404


def test_duplicate_email(client):
    employee_data = {
        "name": "Prem",
        "email": "prem@example.com",
        "department": "IT",
        "salary": 50000
    }

    client.post("/employees", json=employee_data)

    response = client.post("/employees", json=employee_data)

    assert response.status_code == 409


def test_invalid_salary(client):
    employee_data = {
        "name": "Prem",
        "email": "prem@example.com",
        "department": "IT",
        "salary": -5000
    }

    response = client.post("/employees", json=employee_data)

    assert response.status_code == 422