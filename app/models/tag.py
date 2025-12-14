"""Tag data models."""
from pydantic import BaseModel, Field


class TagBase(BaseModel):
    """Base tag model."""
    name: str = Field(..., min_length=1, max_length=50)


class TagCreate(TagBase):
    """Model for creating tags."""
    pass


class TagResponse(TagBase):
    """Model for tag responses."""
    id: str
    usage_count: int = 0

    class Config:
        """Pydantic configuration."""
        from_attributes = True
