"""Topic endpoint tests."""
from fastapi.testclient import TestClient


def test_list_topics(client: TestClient):
    """Test listing topics."""
    response = client.get("/api/topics/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_list_topics_with_pagination(client: TestClient):
    """Test topic pagination."""
    response = client.get("/api/topics/?skip=0&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) <= 5


def test_get_nonexistent_topic(client: TestClient):
    """Test getting a topic that doesn't exist."""
    response = client.get("/api/topics/nonexistent-id")
    assert response.status_code == 404


def test_create_topic(client: TestClient):
    """Test creating a topic."""
    topic_data = {
        "name": "Test Topic",
        "description": "Test description",
        "level": 0
    }
    response = client.post("/api/topics/", json=topic_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == topic_data["name"]
    assert data["description"] == topic_data["description"]
    assert "id" in data
