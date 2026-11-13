import pytest
from app import app
from lib.database_connection import DatabaseConnection

@pytest.fixture
def web_client():
    return app.test_client()

@pytest.fixture
def db_connection():
    connection = DatabaseConnection(test_mode=True)
    connection.connect()
    yield connection
    connection.connection.close()