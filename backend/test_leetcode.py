import pytest
import requests
from datetime import datetime, timedelta, timezone
from leetcode import process_user_stats, fetch_leetcode_data
def test_profile_statistics():

    sample_data = {
        "data": {
            "matchedUser": {
                "username": "TestUser",
                "submitStats": {
                    "acSubmissionNum": [
                        {"difficulty": "All", "count": 100},
                        {"difficulty": "Easy", "count": 50},
                        {"difficulty": "Medium", "count": 40},
                        {"difficulty": "Hard", "count": 10}
                    ]
                }
            },
            "recentAcSubmissionList": []
        }
    }

    result = process_user_stats(sample_data)

    assert result["username"] == "TestUser"
    assert result["total"] == 100
    assert result["easy"] == 50
    assert result["medium"] == 40
    assert result["hard"] == 10
    assert result["today"] == 0

def create_sample_data(submissions):

    return {
        "data": {
            "matchedUser": {
                "username": "TestUser",
                "submitStats": {
                    "acSubmissionNum": [
                        {"difficulty": "All", "count": 100},
                        {"difficulty": "Easy", "count": 50},
                        {"difficulty": "Medium", "count": 40},
                        {"difficulty": "Hard", "count": 10}
                    ]
                }
            },
            "recentAcSubmissionList": submissions
        }
    }

def test_today_submissions():

    now = datetime.now(timezone.utc)
    timestamp = str(int(now.timestamp()))

    submissions = [
        {
            "title": "Two Sum",
            "titleSlug": "two-sum",
            "timestamp": timestamp
        },
        {
            "title": "Valid Anagram",
            "titleSlug": "valid-anagram",
            "timestamp": timestamp
        }
    ]

    data = create_sample_data(submissions)

    result = process_user_stats(data)

    assert result["today"] == 2
    assert len(result["questions"]) == 2

def test_duplicate_submissions():

    timestamp = str(
        int(datetime.now(timezone.utc).timestamp())
    )

    submissions = [
        {
            "title": "Two Sum",
            "titleSlug": "two-sum",
            "timestamp": timestamp
        },
        {
            "title": "Two Sum",
            "titleSlug": "two-sum",
            "timestamp": timestamp
        },
        {
            "title": "Valid Anagram",
            "titleSlug": "valid-anagram",
            "timestamp": timestamp
        }
    ]

    data = create_sample_data(submissions)

    result = process_user_stats(data)

    assert result["today"] == 2
    assert len(result["questions"]) == 2

def test_previous_day_submissions():

    now = datetime.now(timezone.utc)

    today_timestamp = str(int(now.timestamp()))

    yesterday_timestamp = str(
        int((now - timedelta(days=1)).timestamp())
    )

    submissions = [
        {
            "title": "Two Sum",
            "titleSlug": "two-sum",
            "timestamp": today_timestamp
        },
        {
            "title": "Valid Anagram",
            "titleSlug": "valid-anagram",
            "timestamp": yesterday_timestamp
        }
    ]

    data = create_sample_data(submissions)

    result = process_user_stats(data)

    assert result["today"] == 1
    assert len(result["questions"]) == 1
    assert result["questions"][0]["title"] == "Two Sum"

def test_connection_error(monkeypatch):

    def fake_post(*args, **kwargs):
        raise requests.exceptions.ConnectionError()

    monkeypatch.setattr(requests, "post", fake_post)

    with pytest.raises(
        ValueError,
        match="Unable to connect to LeetCode"
    ):
        fetch_leetcode_data("TestUser")

def test_timeout(monkeypatch):

    def fake_post(*args, **kwargs):
        raise requests.exceptions.Timeout()

    monkeypatch.setattr(requests, "post", fake_post)

    with pytest.raises(
        ValueError,
        match="LeetCode request timed out"
    ):
        fetch_leetcode_data("TestUser")

def test_invalid_username(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return {
                "errors": [
                    {"message": "That user does not exist."}
                ]
            }

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(requests, "post", fake_post)

    with pytest.raises(
        ValueError,
        match="That user does not exist"
    ):
        fetch_leetcode_data("InvalidUser")
        