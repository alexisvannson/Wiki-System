"""Topic data models."""
from typing import Optional
from pydantic import BaseModel, Field


class TopicBase(BaseModel):
    """Base topic model."""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None


class TopicCreate(TopicBase):
    """Model for creating topics."""
    parent_id: Optional[str] = None
    level: int = 0


class TopicUpdate(BaseModel):
    """Model for updating topics."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None


class TopicResponse(TopicBase):
    """Model for topic responses."""
    id: str
    level: int
    article_count: int = 0
    subtopic_count: int = 0

    class Config:
        """Pydantic configuration."""
        from_attributes = True
