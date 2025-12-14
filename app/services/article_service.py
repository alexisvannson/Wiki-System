"""Article service layer."""
import uuid
from datetime import datetime
from typing import List, Optional
from app.database.neo4j_connection import neo4j_conn
from app.models.article import ArticleCreate, ArticleResponse, ArticleUpdate


class ArticleService:
    """Service for article operations."""

    async def create_article(self, article: ArticleCreate) -> ArticleResponse:
        """
        Create a new article.

        Args:
            article: Article data

        Returns:
            ArticleResponse: Created article
        """
        article_id = str(uuid.uuid4())
        now = datetime.now()

        # Create article node
        query = """
        CREATE (a:Article {
            id: $id,
            title: $title,
            content: $content,
            created_at: $created_at,
            updated_at: $updated_at,
            views: 0
        })
        WITH a
        MATCH (author:Author {id: $author_id})
        CREATE (a)-[:AUTHORED_BY]->(author)
        RETURN a, author.name as author_name
        """

        result = neo4j_conn.execute_query(query, {
            "id": article_id,
            "title": article.title,
            "content": article.content,
            "created_at": now,
            "updated_at": now,
            "author_id": article.author_id
        })

        if not result:
            raise Exception("Failed to create article")

        # Link to topics
        for topic_id in article.topic_ids:
            topic_query = """
            MATCH (a:Article {id: $article_id})
            MATCH (t:Topic {id: $topic_id})
            CREATE (a)-[:BELONGS_TO]->(t)
            """
            neo4j_conn.execute_query(topic_query, {
                "article_id": article_id,
                "topic_id": topic_id
            })

        # Link to tags
        for tag_name in article.tag_names:
            tag_query = """
            MERGE (t:Tag {name: $tag_name})
            ON CREATE SET t.id = $tag_id, t.usage_count = 1
            ON MATCH SET t.usage_count = t.usage_count + 1
            WITH t
            MATCH (a:Article {id: $article_id})
            CREATE (a)-[:TAGGED_WITH]->(t)
            """
            neo4j_conn.execute_query(tag_query, {
                "tag_name": tag_name,
                "tag_id": str(uuid.uuid4()),
                "article_id": article_id
            })

        # Fetch complete article
        return await self.get_article(article_id)

    async def get_article(self, article_id: str) -> Optional[ArticleResponse]:
        """
        Get article by ID.

        Args:
            article_id: Article ID

        Returns:
            ArticleResponse: Article data or None
        """
        query = """
        MATCH (a:Article {id: $id})-[:AUTHORED_BY]->(author:Author)
        OPTIONAL MATCH (a)-[:BELONGS_TO]->(topic:Topic)
        OPTIONAL MATCH (a)-[:TAGGED_WITH]->(tag:Tag)
        RETURN a, author.name as author_name,
               collect(DISTINCT topic.name) as topics,
               collect(DISTINCT tag.name) as tags
        """

        result = neo4j_conn.execute_query(query, {"id": article_id})

        if not result:
            return None

        data = result[0]
        article_data = data["a"]

        return ArticleResponse(
            id=article_data["id"],
            title=article_data["title"],
            content=article_data["content"],
            created_at=article_data["created_at"],
            updated_at=article_data["updated_at"],
            views=article_data.get("views", 0),
            author_name=data["author_name"],
            topics=[t for t in data["topics"] if t],
            tags=[t for t in data["tags"] if t]
        )

    async def list_articles(self, skip: int = 0, limit: int = 10) -> List[ArticleResponse]:
        """
        List all articles with pagination.

        Args:
            skip: Number to skip
            limit: Max number to return

        Returns:
            List[ArticleResponse]: List of articles
        """
        query = """
        MATCH (a:Article)-[:AUTHORED_BY]->(author:Author)
        OPTIONAL MATCH (a)-[:BELONGS_TO]->(topic:Topic)
        OPTIONAL MATCH (a)-[:TAGGED_WITH]->(tag:Tag)
        WITH a, author.name as author_name,
             collect(DISTINCT topic.name) as topics,
             collect(DISTINCT tag.name) as tags
        ORDER BY a.created_at DESC
        SKIP $skip
        LIMIT $limit
        RETURN a, author_name, topics, tags
        """

        results = neo4j_conn.execute_query(query, {"skip": skip, "limit": limit})

        articles = []
        for data in results:
            article_data = data["a"]
            articles.append(ArticleResponse(
                id=article_data["id"],
                title=article_data["title"],
                content=article_data["content"],
                created_at=article_data["created_at"],
                updated_at=article_data["updated_at"],
                views=article_data.get("views", 0),
                author_name=data["author_name"],
                topics=[t for t in data["topics"] if t],
                tags=[t for t in data["tags"] if t]
            ))

        return articles

    async def update_article(self, article_id: str, article: ArticleUpdate) -> Optional[ArticleResponse]:
        """
        Update an article.

        Args:
            article_id: Article ID
            article: Update data

        Returns:
            ArticleResponse: Updated article or None
        """
        update_fields = []
        params = {"id": article_id, "updated_at": datetime.now()}

        if article.title is not None:
            update_fields.append("a.title = $title")
            params["title"] = article.title

        if article.content is not None:
            update_fields.append("a.content = $content")
            params["content"] = article.content

        if not update_fields:
            return await self.get_article(article_id)

        update_fields.append("a.updated_at = $updated_at")

        query = f"""
        MATCH (a:Article {{id: $id}})
        SET {', '.join(update_fields)}
        RETURN a
        """

        result = neo4j_conn.execute_query(query, params)

        if not result:
            return None

        # Update tags if provided
        if article.tag_names is not None:
            # Remove existing tags
            neo4j_conn.execute_query(
                "MATCH (a:Article {id: $id})-[r:TAGGED_WITH]->() DELETE r",
                {"id": article_id}
            )

            # Add new tags
            for tag_name in article.tag_names:
                tag_query = """
                MERGE (t:Tag {name: $tag_name})
                ON CREATE SET t.id = $tag_id, t.usage_count = 1
                ON MATCH SET t.usage_count = t.usage_count + 1
                WITH t
                MATCH (a:Article {id: $article_id})
                CREATE (a)-[:TAGGED_WITH]->(t)
                """
                neo4j_conn.execute_query(tag_query, {
                    "tag_name": tag_name,
                    "tag_id": str(uuid.uuid4()),
                    "article_id": article_id
                })

        return await self.get_article(article_id)

    async def delete_article(self, article_id: str) -> bool:
        """
        Delete an article.

        Args:
            article_id: Article ID

        Returns:
            bool: True if deleted, False otherwise
        """
        query = """
        MATCH (a:Article {id: $id})
        DETACH DELETE a
        RETURN count(a) as deleted
        """

        result = neo4j_conn.execute_query(query, {"id": article_id})
        return result[0]["deleted"] > 0 if result else False

    async def increment_views(self, article_id: str) -> bool:
        """
        Increment article view count.

        Args:
            article_id: Article ID

        Returns:
            bool: True if successful
        """
        query = """
        MATCH (a:Article {id: $id})
        SET a.views = a.views + 1
        RETURN a.views as views
        """

        result = neo4j_conn.execute_query(query, {"id": article_id})
        return bool(result)
