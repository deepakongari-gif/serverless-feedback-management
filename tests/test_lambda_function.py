import json
import pytest

from src import lambda_function


class MockDynamoDBTable:
    def __init__(self):
        self.items = []

    def put_item(self, Item):
        self.items.append(Item)


@pytest.fixture
def mock_table(monkeypatch):
    fake_table = MockDynamoDBTable()
    monkeypatch.setattr(lambda_function, "table", fake_table)
    return fake_table


def test_valid_feedback(mock_table):
    event = {
        "body": json.dumps({
            "name": "Deepa",
            "email": "deepa@example.com",
            "message": "Great application!"
        })
    }
    result = lambda_function.lambda_handler(event, None)
    assert result["statusCode"] == 201
    assert len(mock_table.items) == 1
    body = json.loads(result["body"])
    assert body["message"] == "Feedback submitted successfully"
    assert "feedback_id" in body


def test_missing_fields(mock_table):
    event = {"body": json.dumps({"name": "Deepa"})}
    result = lambda_function.lambda_handler(event, None)
    assert result["statusCode"] == 400
    assert len(mock_table.items) == 0


def test_invalid_email(mock_table):
    event = {
        "body": json.dumps({
            "name": "Deepa",
            "email": "invalid-email",
            "message": "Good application"
        })
    }
    result = lambda_function.lambda_handler(event, None)
    assert result["statusCode"] == 400


def test_invalid_json(mock_table):
    event = {"body": "{invalid json}"}
    result = lambda_function.lambda_handler(event, None)
    assert result["statusCode"] == 400


def test_database_failure(monkeypatch):
    class FailedTable:
        def put_item(self, Item):
            raise Exception("Database unavailable")

    monkeypatch.setattr(lambda_function, "table", FailedTable())

    event = {
        "body": json.dumps({
            "name": "Deepa",
            "email": "deepa@example.com",
            "message": "Testing database failure"
        })
    }
    result = lambda_function.lambda_handler(event, None)
    assert result["statusCode"] == 500
