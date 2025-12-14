"""Health check endpoints."""
from fastapi import APIRouter, HTTPException
from app.database.neo4j_connection import neo4j_conn

router = APIRouter()


@router.get("/health")
async def health_check():
    """
    Check API and database health.

    Returns:
        dict: Health status
    """
    try:
        # Check Neo4j connectivity
        neo4j_healthy = neo4j_conn.verify_connectivity()

        # Get database stats
        stats = {}
        if neo4j_healthy:
            query = """
            MATCH (a:Article) WITH count(a) as articles
            MATCH (au:Author) WITH articles, count(au) as authors
            MATCH (t:Topic) WITH articles, authors, count(t) as topics
            RETURN articles, authors, topics
            """
            result = neo4j_conn.execute_query(query)
            if result:
                stats = result[0]

        return {
            "status": "healthy" if neo4j_healthy else "unhealthy",
            "database": "connected" if neo4j_healthy else "disconnected",
            "stats": stats
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
