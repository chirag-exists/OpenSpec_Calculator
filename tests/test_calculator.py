import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_index_route(client):
    """Verify that the home page loads successfully with the correct HTML elements."""
    response = client.get("/")
    assert response.status_code == 200
    assert b"OpenSpec Calculator" in response.data
    assert b"btn-equals" in response.data


def test_calculate_addition(client):
    """Verify standard addition operation."""
    response = client.post("/calculate", json={"num1": 10, "num2": 5, "operation": "add"})
    assert response.status_code == 200
    assert response.get_json() == {"result": 15.0}


def test_calculate_subtraction(client):
    """Verify standard subtraction operation."""
    response = client.post("/calculate", json={"num1": 10, "num2": 5, "operation": "subtract"})
    assert response.status_code == 200
    assert response.get_json() == {"result": 5.0}


def test_calculate_multiplication(client):
    """Verify standard multiplication operation."""
    response = client.post("/calculate", json={"num1": 10, "num2": 5, "operation": "multiply"})
    assert response.status_code == 200
    assert response.get_json() == {"result": 50.0}


def test_calculate_division(client):
    """Verify standard division operation."""
    response = client.post("/calculate", json={"num1": 10, "num2": 5, "operation": "divide"})
    assert response.status_code == 200
    assert response.get_json() == {"result": 2.0}


def test_calculate_division_by_zero(client):
    """Verify division by zero is handled safely with a 400 error."""
    response = client.post("/calculate", json={"num1": 10, "num2": 0, "operation": "divide"})
    assert response.status_code == 400
    assert response.get_json() == {"error": "Division by zero"}


def test_calculate_missing_fields(client):
    """Verify missing fields in payload return 400 error."""
    response = client.post("/calculate", json={"num1": 10, "operation": "add"})
    assert response.status_code == 400
    assert response.get_json() == {"error": "Missing required fields"}


def test_calculate_invalid_number_format(client):
    """Verify invalid/non-numeric formats return 400 error."""
    response = client.post("/calculate", json={"num1": "hello", "num2": 5, "operation": "add"})
    assert response.status_code == 400
    assert response.get_json() == {"error": "Invalid number format"}


def test_calculate_invalid_operation(client):
    """Verify unknown/invalid operation IDs return 400 error."""
    response = client.post("/calculate", json={"num1": 10, "num2": 5, "operation": "modulus"})
    assert response.status_code == 400
    assert response.get_json() == {"error": "Invalid operation"}
