"""Author service layer."""
import uuid
from datetime import datetime
from typing import List, Optional
from app.database.neo4j_connection import neo4j_conn
from app.models.author import AuthorCreate, AuthorResponse, AuthorUpdate


class AuthorService:
    """Service for author operations."""

    async def create_author(self, author: AuthorCreate) -> AuthorResponse:
        """
        Create a new author.

        Args:
            author: Author data

        Returns:
            AuthorResponse: Created author
        """
        author_id = str(uuid.uuid4())

        query = """
        CREATE (a:Author {
            id: $id,
            name: $name,
            email: $email,
            bio: $bio,
            joined_at: datetime()
        })
        RETURN a
        """

        result = neo4j_conn.execute_query(query, {
            "id": author_id,
            "name": author.name,
            "email": author.email,
            "bio": author.bio
        })

        if not result:
            raise Exception("Failed to create author")

        return await self.get_author(author_id)

    async def get_author(self, author_id: str) -> Optional[AuthorResponse]:
        """
        Get author by ID.

        Args:
            author_id: Author ID

        Returns:
            AuthorResponse: Author data or None
        """
        query = """
        MATCH (a:Author {id: $id})
        OPTIONAL MATCH (article:Article)-[:AUTHORED_BY]->(a)
        RETURN a, count(article) as article_count
        """

        result = neo4j_conn.execute_query(query, {"id": author_id})

        if not result:
            return None

        data = result[0]
        author_data = data["a"]

        return AuthorResponse(
            id=author_data["id"],
            name=author_data["name"],
            email=author_data["email"],
            bio=author_data.get("bio"),
            joined_at=author_data["joined_at"],
            article_count=data["article_count"]
        )

    async def list_authors(self, skip: int = 0, limit: int = 10) -> List[AuthorResponse]:
        """
        List all authors with pagination.

        Args:
            skip: Number to skip
            limit: Max number to return

        Returns:
            List[AuthorResponse]: List of authors
        """
        query = """
        MATCH (a:Author)
        OPTIONAL MATCH (article:Article)-[:AUTHORED_BY]->(a)
        WITH a, count(article) as article_count
        ORDER BY a.joined_at DESC
        SKIP $skip
        LIMIT $limit
        RETURN a, article_count
        """

        results = neo4j_conn.execute_query(query, {"skip": skip, "limit": limit})

        authors = []
        for data in results:
            author_data = data["a"]
            authors.append(AuthorResponse(
                id=author_data["id"],
                name=author_data["name"],
                email=author_data["email"],
                bio=author_data.get("bio"),
                joined_at=author_data["joined_at"],
                article_count=data["article_count"]
            ))

        return authors

    async def update_author(self, author_id: str, author: AuthorUpdate) -> Optional[AuthorResponse]:
        """
        Update an author.

        Args:
            author_id: Author ID
            author: Update data

        Returns:
            AuthorResponse: Updated author or None
        """
        update_fields = []
        params = {"id": author_id}

        if author.name is not None:
            update_fields.append("a.name = $name")
            params["name"] = author.name

        if author.bio is not None:
            update_fields.append("a.bio = $bio")
            params["bio"] = author.bio

        if not update_fields:
            return await self.get_author(author_id)

        query = f"""
        MATCH (a:Author {{id: $id}})
        SET {', '.join(update_fields)}
        RETURN a
        """

        result = neo4j_conn.execute_query(query, params)

        if not result:
            return None

        return await self.get_author(author_id)

    async def delete_author(self, author_id: str) -> bool:
        """
        Delete an author.

        Args:
            author_id: Author ID

        Returns:
            bool: True if deleted, False otherwise
        """
        query = """
        MATCH (a:Author {id: $id})
        DETACH DELETE a
        RETURN count(a) as deleted
        """

        result = neo4j_conn.execute_query(query, {"id": author_id})
        return result[0]["deleted"] > 0 if result else False
