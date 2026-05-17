# tests/conftest.py
import pytest
from app import app as flask_app


@pytest.fixture(scope="session")
def app():
    """
    Sets the Flask app fixture to session scope to prevent 
    ScopeMismatch errors with the live_server fixture.
    """
    flask_app.config.update({
        "TESTING": True,
    })
    yield flask_app


@pytest.fixture(scope="session")
def client(app):
    """
    Updates client fixture scope to match the session-scoped app fixture.
    """
    return app.test_client()