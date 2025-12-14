"""Author data models."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class AuthorBase(BaseModel):
    """Base author model."""
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr


class AuthorCreate(AuthorBase):
    """Model for creating authors."""
    bio: Optional[str] = None


class AuthorUpdate(BaseModel):
    """Model for updating authors."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    bio: Optional[str] = None


class AuthorResponse(AuthorBase):
    """Model for author responses."""
    id: str
    bio: Optional[str] = None
    joined_at: datetime
    article_count: int = 0

    class Config:
        """Pydantic configuration."""
        from_attributes = True
