import pytest
from app import app

@pytest.fixture
def web_client():
    return app.test_client()