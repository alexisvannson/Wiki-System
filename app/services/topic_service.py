"""Topic service layer."""
import uuid
from typing import List, Optional
from app.database.neo4j_connection import neo4j_conn
from app.models.topic import TopicCreate, TopicResponse, TopicUpdate


class TopicService:
    """Service for topic operations."""

    async def create_topic(self, topic: TopicCreate) -> TopicResponse:
        """
        Create a new topic.

        Args:
            topic: Topic data

        Returns:
            TopicResponse: Created topic
        """
        topic_id = str(uuid.uuid4())

        if topic.parent_id:
            query = """
            CREATE (t:Topic {
                id: $id,
                name: $name,
                description: $description,
                level: $level
            })
            WITH t
            MATCH (parent:Topic {id: $parent_id})
            CREATE (parent)-[:PARENT_OF]->(t)
            RETURN t
            """
            params = {
                "id": topic_id,
                "name": topic.name,
                "description": topic.description,
                "level": topic.level,
                "parent_id": topic.parent_id
            }
        else:
            query = """
            CREATE (t:Topic {
                id: $id,
                name: $name,
                description: $description,
                level: $level
            })
            RETURN t
            """
            params = {
                "id": topic_id,
                "name": topic.name,
                "description": topic.description,
                "level": topic.level
            }

        result = neo4j_conn.execute_query(query, params)

        if not result:
            raise Exception("Failed to create topic")

        return await self.get_topic(topic_id)

    async def get_topic(self, topic_id: str) -> Optional[TopicResponse]:
        """
        Get topic by ID.

        Args:
            topic_id: Topic ID

        Returns:
            TopicResponse: Topic data or None
        """
        query = """
        MATCH (t:Topic {id: $id})
        OPTIONAL MATCH (article:Article)-[:BELONGS_TO]->(t)
        OPTIONAL MATCH (t)-[:PARENT_OF]->(subtopic:Topic)
        RETURN t, count(DISTINCT article) as article_count,
               count(DISTINCT subtopic) as subtopic_count
        """

        result = neo4j_conn.execute_query(query, {"id": topic_id})

        if not result:
            return None

        data = result[0]
        topic_data = data["t"]

        return TopicResponse(
            id=topic_data["id"],
            name=topic_data["name"],
            description=topic_data.get("description"),
            level=topic_data["level"],
            article_count=data["article_count"],
            subtopic_count=data["subtopic_count"]
        )

    async def list_topics(self, skip: int = 0, limit: int = 10) -> List[TopicResponse]:
        """
        List all topics with pagination.

        Args:
            skip: Number to skip
            limit: Max number to return

        Returns:
            List[TopicResponse]: List of topics
        """
        query = """
        MATCH (t:Topic)
        OPTIONAL MATCH (article:Article)-[:BELONGS_TO]->(t)
        OPTIONAL MATCH (t)-[:PARENT_OF]->(subtopic:Topic)
        WITH t, count(DISTINCT article) as article_count,
             count(DISTINCT subtopic) as subtopic_count
        ORDER BY t.name
        SKIP $skip
        LIMIT $limit
        RETURN t, article_count, subtopic_count
        """

        results = neo4j_conn.execute_query(query, {"skip": skip, "limit": limit})

        topics = []
        for data in results:
            topic_data = data["t"]
            topics.append(TopicResponse(
                id=topic_data["id"],
                name=topic_data["name"],
                description=topic_data.get("description"),
                level=topic_data["level"],
                article_count=data["article_count"],
                subtopic_count=data["subtopic_count"]
            ))

        return topics

    async def update_topic(self, topic_id: str, topic: TopicUpdate) -> Optional[TopicResponse]:
        """
        Update a topic.

        Args:
            topic_id: Topic ID
            topic: Update data

        Returns:
            TopicResponse: Updated topic or None
        """
        update_fields = []
        params = {"id": topic_id}

        if topic.name is not None:
            update_fields.append("t.name = $name")
            params["name"] = topic.name

        if topic.description is not None:
            update_fields.append("t.description = $description")
            params["description"] = topic.description

        if not update_fields:
            return await self.get_topic(topic_id)

        query = f"""
        MATCH (t:Topic {{id: $id}})
        SET {', '.join(update_fields)}
        RETURN t
        """

        result = neo4j_conn.execute_query(query, params)

        if not result:
            return None

        return await self.get_topic(topic_id)

    async def delete_topic(self, topic_id: str) -> bool:
        """
        Delete a topic.

        Args:
            topic_id: Topic ID

        Returns:
            bool: True if deleted, False otherwise
        """
        query = """
        MATCH (t:Topic {id: $id})
        DETACH DELETE t
        RETURN count(t) as deleted
        """

        result = neo4j_conn.execute_query(query, {"id": topic_id})
        return result[0]["deleted"] > 0 if result else False
