"""FastAPI main application."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.neo4j_connection import neo4j_conn
from app.routers import articles, authors, topics, health

# Create FastAPI app
app = FastAPI(
    title="Wiki Knowledge Graph API",
    description="A knowledge graph system for articles, authors, and topics",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api", tags=["Health"])
app.include_router(articles.router, prefix="/api/articles", tags=["Articles"])
app.include_router(authors.router, prefix="/api/authors", tags=["Authors"])
app.include_router(topics.router, prefix="/api/topics", tags=["Topics"])


@app.on_event("startup")
async def startup_event():
    """Initialize database connection on startup."""
    print("🚀 Starting Wiki Knowledge Graph API...")
    if neo4j_conn.verify_connectivity():
        print("✅ Neo4j connection established")
    else:
        print("❌ Failed to connect to Neo4j")


@app.on_event("shutdown")
async def shutdown_event():
    """Close database connection on shutdown."""
    print("👋 Shutting down Wiki Knowledge Graph API...")
    neo4j_conn.close()


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Wiki Knowledge Graph API",
        "docs": "/docs",
        "health": "/api/health"
    }
