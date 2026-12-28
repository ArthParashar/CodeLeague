from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Welcome to CodeLeague API",
        "version": "0.1.0"
    }

def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy",
        "service": "CodeLeague Backend"
    }

def test_user():

    response = client.get("/user/ArthParashar")

    assert response.status_code == 200

    assert response.json() == {
        "username": "ArthParashar",
        "message": "User endpoint working"
    }

def test_leaderboard_default():

    response = client.get("/leaderboard")

    assert response.status_code == 200

    data = response.json()

    assert data["limit"] == 10
    assert data["sort"] == "today"

def test_leaderboard_custom():

    response = client.get(
        "/leaderboard?limit=5&sort=total"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["limit"] == 5
    assert data["sort"] == "total"

def test_invalid_limit():

    response = client.get(
        "/leaderboard?limit=hello"
    )

    assert response.status_code == 422

def test_not_found():

    response = client.get("/unknown")

    assert response.status_code == 404