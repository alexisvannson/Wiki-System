"""Article endpoints."""
from typing import List
from fastapi import APIRouter, HTTPException, Query
from app.models.article import ArticleCreate, ArticleResponse, ArticleUpdate
from app.services.article_service import ArticleService

router = APIRouter()
article_service = ArticleService()


@router.post("/", response_model=ArticleResponse, status_code=201)
async def create_article(article: ArticleCreate):
    """
    Create a new article.

    Args:
        article: Article data

    Returns:
        ArticleResponse: Created article
    """
    try:
        return await article_service.create_article(article)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{article_id}", response_model=ArticleResponse)
async def get_article(article_id: str):
    """
    Get article by ID.

    Args:
        article_id: Article ID

    Returns:
        ArticleResponse: Article data
    """
    article = await article_service.get_article(article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")

    # Increment view count
    await article_service.increment_views(article_id)

    return article


@router.get("/", response_model=List[ArticleResponse])
async def list_articles(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    """
    List all articles with pagination.

    Args:
        skip: Number of articles to skip
        limit: Maximum number of articles to return

    Returns:
        List[ArticleResponse]: List of articles
    """
    return await article_service.list_articles(skip, limit)


@router.put("/{article_id}", response_model=ArticleResponse)
async def update_article(article_id: str, article: ArticleUpdate):
    """
    Update an article.

    Args:
        article_id: Article ID
        article: Update data

    Returns:
        ArticleResponse: Updated article
    """
    updated = await article_service.update_article(article_id, article)
    if not updated:
        raise HTTPException(status_code=404, detail="Article not found")
    return updated


@router.delete("/{article_id}", status_code=204)
async def delete_article(article_id: str):
    """
    Delete an article.

    Args:
        article_id: Article ID
    """
    deleted = await article_service.delete_article(article_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Article not found")
