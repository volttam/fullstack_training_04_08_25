from fastapi.testclient import TestClient
from main import app
from utils.logger import logger
import pytest

client = TestClient(app)

def test_get_messages():
    logger.info(f"Testing get_messages endpoint")
    response = client.get("/messages")
    assert response.status_code == 200
    messages = response.json()
    logger.debug(f"messages are: {messages}")
    assert len(messages) > 0, f"Expected at least one message in the database, but got {len(messages)}"
    for msg in messages:
        assert len(msg["content"]) > 0, f"Message '{msg}' content is empty"
