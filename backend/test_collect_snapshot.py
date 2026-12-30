from unittest.mock import patch

import pytest

from collect_snapshot import collect_snapshot


SAMPLE_STATS = {
    "username": "test_user",
    "total": 100,
    "easy": 50,
    "medium": 40,
    "hard": 10,
    "today": 3,
    "questions": []
}


def test_successful_snapshot_collection():
    with patch(
        "collect_snapshot.get_user_stats",
        return_value=SAMPLE_STATS
    ) as mock_stats:

        with patch(
            "collect_snapshot.save_snapshot",
            return_value=1
        ) as mock_save:

            snapshot_id = collect_snapshot("test_user")

            assert snapshot_id == 1

            mock_stats.assert_called_once_with("test_user")
            mock_save.assert_called_once()


def test_correct_statistics_mapping():
    with patch(
        "collect_snapshot.get_user_stats",
        return_value=SAMPLE_STATS
    ):
        with patch(
            "collect_snapshot.save_snapshot",
            return_value=1
        ) as mock_save:

            collect_snapshot("test_user")

            mock_save.assert_called_once_with(
                username="test_user",
                total_solved=100,
                easy_solved=50,
                medium_solved=40,
                hard_solved=10
            )


def test_invalid_username():
    with patch(
        "collect_snapshot.get_user_stats",
        side_effect=ValueError("User not found")
    ):
        with patch(
            "collect_snapshot.save_snapshot"
        ) as mock_save:

            with pytest.raises(ValueError, match="User not found"):
                collect_snapshot("invalid_user")

            mock_save.assert_not_called()


def test_network_failure():
    with patch(
        "collect_snapshot.get_user_stats",
        side_effect=ConnectionError("Network unavailable")
    ):
        with patch(
            "collect_snapshot.save_snapshot"
        ) as mock_save:

            with pytest.raises(
                ConnectionError,
                match="Network unavailable"
            ):
                collect_snapshot("test_user")

            mock_save.assert_not_called()


def test_database_failure():
    with patch(
        "collect_snapshot.get_user_stats",
        return_value=SAMPLE_STATS
    ):
        with patch(
            "collect_snapshot.save_snapshot",
            side_effect=Exception("Database insertion failed")
        ):
            with pytest.raises(
                Exception,
                match="Database insertion failed"
            ):
                collect_snapshot("test_user")


def test_zero_solved_questions():
    zero_stats = {
        "username": "new_user",
        "total": 0,
        "easy": 0,
        "medium": 0,
        "hard": 0,
        "today": 0,
        "questions": []
    }

    with patch(
        "collect_snapshot.get_user_stats",
        return_value=zero_stats
    ):
        with patch(
            "collect_snapshot.save_snapshot",
            return_value=2
        ) as mock_save:

            snapshot_id = collect_snapshot("new_user")

            assert snapshot_id == 2

            mock_save.assert_called_once_with(
                username="new_user",
                total_solved=0,
                easy_solved=0,
                medium_solved=0,
                hard_solved=0
            )