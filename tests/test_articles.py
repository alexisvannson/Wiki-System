"""Article endpoint tests."""
import pytest
from fastapi.testclient import TestClient


def test_list_articles(client: TestClient):
    """Test listing articles."""
    response = client.get("/api/articles/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_list_articles_with_pagination(client: TestClient):
    """Test article pagination."""
    response = client.get("/api/articles/?skip=0&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) <= 5


def test_get_nonexistent_article(client: TestClient):
    """Test getting an article that doesn't exist."""
    response = client.get("/api/articles/nonexistent-id")
    assert response.status_code == 404


@pytest.mark.skip(reason="Requires database setup with test data")
def test_create_article(client: TestClient):
    """Test creating an article."""
    # This test requires an existing author
    # Skip for now - will be implemented in integration tests
    pass
