from unittest.mock import patch, MagicMock

import pytest

from database import (
    get_db_connection,
    get_or_create_user,
    save_snapshot,
    get_user_history
)


def test_database_connection():
    with patch("database.mysql.connector.connect") as mock_connect:
        mock_connection = MagicMock()
        mock_connect.return_value = mock_connection

        connection = get_db_connection()

        assert connection is mock_connection
        mock_connect.assert_called_once()


def test_get_or_create_user():
    with patch("database.get_db_connection") as mock_connect:
        connection = mock_connect.return_value
        cursor = connection.cursor.return_value

        cursor.fetchone.return_value = (1,)

        user_id = get_or_create_user("test_user")

        assert user_id == 1
        assert cursor.execute.call_count == 2
        connection.commit.assert_called_once()
        cursor.close.assert_called_once()
        connection.close.assert_called_once()


def test_save_snapshot():
    with patch("database.get_or_create_user", return_value=1):
        with patch("database.get_db_connection") as mock_connect:
            connection = mock_connect.return_value
            cursor = connection.cursor.return_value

            cursor.lastrowid = 5

            snapshot_id = save_snapshot(
                "test_user", 100, 50, 40, 10
            )

            assert snapshot_id == 5

            assert cursor.execute.call_args.args[1] == (
                1, 100, 50, 40, 10
            )

            connection.commit.assert_called_once()
            cursor.close.assert_called_once()
            connection.close.assert_called_once()


def test_get_user_history():
    with patch("database.get_db_connection") as mock_connect:
        connection = mock_connect.return_value
        cursor = connection.cursor.return_value

        expected_history = [
            {
                "username": "test_user",
                "snapshot_id": 1,
                "total_solved": 100,
                "easy_solved": 50,
                "medium_solved": 40,
                "hard_solved": 10
            }
        ]

        cursor.fetchall.return_value = expected_history

        history = get_user_history("test_user")

        assert history == expected_history
        connection.cursor.assert_called_once_with(dictionary=True)
        cursor.close.assert_called_once()
        connection.close.assert_called_once()


def test_empty_user_history():
    with patch("database.get_db_connection") as mock_connect:
        connection = mock_connect.return_value
        cursor = connection.cursor.return_value

        cursor.fetchall.return_value = []

        history = get_user_history("unknown_user")

        assert history == []
        cursor.close.assert_called_once()
        connection.close.assert_called_once()


def test_user_creation_failure():
    with patch("database.get_db_connection") as mock_connect:
        connection = mock_connect.return_value
        cursor = connection.cursor.return_value

        cursor.execute.side_effect = Exception("Database error")

        with pytest.raises(Exception, match="Database error"):
            get_or_create_user("test_user")

        connection.rollback.assert_called_once()
        connection.commit.assert_not_called()
        cursor.close.assert_called_once()
        connection.close.assert_called_once()


def test_snapshot_failure():
    with patch("database.get_or_create_user", return_value=1):
        with patch("database.get_db_connection") as mock_connect:
            connection = mock_connect.return_value
            cursor = connection.cursor.return_value

            cursor.execute.side_effect = Exception("Insert failed")

            with pytest.raises(Exception, match="Insert failed"):
                save_snapshot("test_user", 100, 50, 40, 10)

            connection.rollback.assert_called_once()
            connection.commit.assert_not_called()
            cursor.close.assert_called_once()
            connection.close.assert_called_once()