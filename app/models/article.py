"""Article data models."""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class ArticleBase(BaseModel):
    """Base article model."""
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)


class ArticleCreate(ArticleBase):
    """Model for creating articles."""
    author_id: str
    topic_ids: List[str] = []
    tag_names: List[str] = []


class ArticleUpdate(BaseModel):
    """Model for updating articles."""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    content: Optional[str] = Field(None, min_length=1)
    tag_names: Optional[List[str]] = None


class ArticleResponse(ArticleBase):
    """Model for article responses."""
    id: str
    created_at: datetime
    updated_at: datetime
    views: int = 0
    author_name: str
    topics: List[str] = []
    tags: List[str] = []

    class Config:
        """Pydantic configuration."""
        from_attributes = True
