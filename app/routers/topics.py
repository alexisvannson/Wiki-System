"""Topic endpoints."""
from typing import List
from fastapi import APIRouter, HTTPException, Query
from app.models.topic import TopicCreate, TopicResponse, TopicUpdate
from app.services.topic_service import TopicService

router = APIRouter()
topic_service = TopicService()


@router.post("/", response_model=TopicResponse, status_code=201)
async def create_topic(topic: TopicCreate):
    """
    Create a new topic.

    Args:
        topic: Topic data

    Returns:
        TopicResponse: Created topic
    """
    try:
        return await topic_service.create_topic(topic)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{topic_id}", response_model=TopicResponse)
async def get_topic(topic_id: str):
    """
    Get topic by ID.

    Args:
        topic_id: Topic ID

    Returns:
        TopicResponse: Topic data
    """
    topic = await topic_service.get_topic(topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    return topic


@router.get("/", response_model=List[TopicResponse])
async def list_topics(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    """
    List all topics with pagination.

    Args:
        skip: Number of topics to skip
        limit: Maximum number of topics to return

    Returns:
        List[TopicResponse]: List of topics
    """
    return await topic_service.list_topics(skip, limit)


@router.put("/{topic_id}", response_model=TopicResponse)
async def update_topic(topic_id: str, topic: TopicUpdate):
    """
    Update a topic.

    Args:
        topic_id: Topic ID
        topic: Update data

    Returns:
        TopicResponse: Updated topic
    """
    updated = await topic_service.update_topic(topic_id, topic)
    if not updated:
        raise HTTPException(status_code=404, detail="Topic not found")
    return updated


@router.delete("/{topic_id}", status_code=204)
async def delete_topic(topic_id: str):
    """
    Delete a topic.

    Args:
        topic_id: Topic ID
    """
    deleted = await topic_service.delete_topic(topic_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Topic not found")
