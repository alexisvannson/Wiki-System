"""Pytest configuration and fixtures."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database.neo4j_connection import neo4j_conn


@pytest.fixture
def client():
    """Create FastAPI test client."""
    return TestClient(app)


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """Setup test database."""
    # Verify connection
    if neo4j_conn.verify_connectivity():
        print("\n✅ Neo4j connection verified for tests")
    else:
        pytest.skip("Neo4j not available")

    yield

    # Cleanup
    neo4j_conn.close()
