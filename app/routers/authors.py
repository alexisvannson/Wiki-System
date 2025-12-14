"""Author endpoints."""
from typing import List
from fastapi import APIRouter, HTTPException, Query
from app.models.author import AuthorCreate, AuthorResponse, AuthorUpdate
from app.services.author_service import AuthorService

router = APIRouter()
author_service = AuthorService()


@router.post("/", response_model=AuthorResponse, status_code=201)
async def create_author(author: AuthorCreate):
    """
    Create a new author.

    Args:
        author: Author data

    Returns:
        AuthorResponse: Created author
    """
    try:
        return await author_service.create_author(author)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{author_id}", response_model=AuthorResponse)
async def get_author(author_id: str):
    """
    Get author by ID.

    Args:
        author_id: Author ID

    Returns:
        AuthorResponse: Author data
    """
    author = await author_service.get_author(author_id)
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    return author


@router.get("/", response_model=List[AuthorResponse])
async def list_authors(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    """
    List all authors with pagination.

    Args:
        skip: Number of authors to skip
        limit: Maximum number of authors to return

    Returns:
        List[AuthorResponse]: List of authors
    """
    return await author_service.list_authors(skip, limit)


@router.put("/{author_id}", response_model=AuthorResponse)
async def update_author(author_id: str, author: AuthorUpdate):
    """
    Update an author.

    Args:
        author_id: Author ID
        author: Update data

    Returns:
        AuthorResponse: Updated author
    """
    updated = await author_service.update_author(author_id, author)
    if not updated:
        raise HTTPException(status_code=404, detail="Author not found")
    return updated


@router.delete("/{author_id}", status_code=204)
async def delete_author(author_id: str):
    """
    Delete an author.

    Args:
        author_id: Author ID
    """
    deleted = await author_service.delete_author(author_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Author not found")
