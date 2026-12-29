from fastapi.testclient import TestClient
from main import app
from unittest.mock import patch

client = TestClient(app)

sample_user = {
    "username": "TestUser",
    "total": 100,
    "easy": 50,
    "medium": 40,
    "hard": 10,
    "today": 2,
    "questions": [
        {
            "title": "Two Sum",
            "time": "10:00:00 AM"
        },
        {
            "title": "Valid Parentheses",
            "time": "11:00:00 AM"
        }
    ]
}

sample_friend = {
    "username": "FriendUser",
    "total": 200,
    "easy": 100,
    "medium": 80,
    "hard": 20,
    "today": 5,
    "questions": []
}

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

    with patch("main.get_user_stats") as mock_stats:

        mock_stats.return_value = sample_user

        response = client.get("/user/TestUser")

        assert response.status_code == 200

        data = response.json()

        assert data["username"] == "TestUser"
        assert data["total"] == 100
        assert data["easy"] == 50
        assert data["medium"] == 40
        assert data["hard"] == 10
        assert data["today"] == 2

        mock_stats.assert_called_once_with("TestUser")

def test_leaderboard_default():

    with patch("main.get_user_stats") as mock_stats:

        mock_stats.side_effect = [
            sample_user,
            sample_friend
        ]

        response = client.get(
            "/leaderboard?usernames=TestUser,FriendUser"
        )

        assert response.status_code == 200

        data = response.json()

        assert data["total_users"] == 2

        assert data["leaderboard"][0]["username"] == "FriendUser"
        assert data["leaderboard"][1]["username"] == "TestUser"

        assert mock_stats.call_count == 2

def test_leaderboard_custom():

    with patch("main.get_user_stats") as mock_stats:

        mock_stats.side_effect = [
            sample_user,
            sample_friend
        ]

        response = client.get(
            "/leaderboard?usernames=TestUser,FriendUser&limit=1"
        )

        assert response.status_code == 200

        data = response.json()

        assert len(data["leaderboard"]) == 1

        assert data["leaderboard"][0]["username"] == "FriendUser"

def test_invalid_limit():

    assert client.get("/leaderboard?limit=-5").status_code == 422

    assert client.get("/leaderboard?limit=0").status_code == 422

    assert client.get("/leaderboard?limit=100").status_code == 422

def test_not_found():

    response = client.get("/unknown")

    assert response.status_code == 404

def test_duplicate_usernames():

    with patch("main.get_user_stats") as mock_stats:

        mock_stats.return_value = sample_user

        response = client.get(
            "/leaderboard?usernames=TestUser,TestUser,testuser"
        )

        assert response.status_code == 200

        data = response.json()

        assert data["total_users"] == 1

        assert len(data["leaderboard"]) == 1

        assert mock_stats.call_count == 1

def test_empty_usernames():

    response = client.get("/leaderboard?usernames=")

    assert response.status_code == 400

def test_invalid_leetcode_user():

    with patch("main.get_user_stats") as mock_stats:

        mock_stats.side_effect = Exception(
            "GraphQL error: That user does not exist."
        )

        response = client.get("/user/InvalidUser")

        assert response.status_code == 404

        assert response.json()["detail"] == "LeetCode user not found"

def test_user_connection_error():

    with patch("main.get_user_stats") as mock_stats:

        mock_stats.side_effect = Exception(
            "Unable to connect to LeetCode"
        )

        response = client.get("/user/TestUser")

        assert response.status_code == 503

def test_user_timeout():

    with patch("main.get_user_stats") as mock_stats:

        mock_stats.side_effect = Exception(
            "Request to LeetCode timed out"
        )

        response = client.get("/user/TestUser")

        assert response.status_code == 504

def test_leaderboard_partial_failure():

    with patch("main.get_user_stats") as mock_stats:

        mock_stats.side_effect = [
            sample_user,
            Exception("GraphQL error: That user does not exist.")
        ]

        response = client.get(
            "/leaderboard?usernames=TestUser,InvalidUser"
        )

        assert response.status_code == 200

        data = response.json()

        assert len(data["leaderboard"]) == 1

        assert data["leaderboard"][0]["username"] == "TestUser"