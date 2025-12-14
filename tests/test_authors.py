"""Author endpoint tests."""
from fastapi.testclient import TestClient


def test_list_authors(client: TestClient):
    """Test listing authors."""
    response = client.get("/api/authors/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_list_authors_with_pagination(client: TestClient):
    """Test author pagination."""
    response = client.get("/api/authors/?skip=0&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) <= 5


def test_get_nonexistent_author(client: TestClient):
    """Test getting an author that doesn't exist."""
    response = client.get("/api/authors/nonexistent-id")
    assert response.status_code == 404


def test_create_author(client: TestClient):
    """Test creating an author."""
    author_data = {
        "name": "Test Author",
        "email": "test@example.com",
        "bio": "Test bio"
    }
    response = client.post("/api/authors/", json=author_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == author_data["name"]
    assert data["email"] == author_data["email"]
    assert "id" in data
