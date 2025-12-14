# Wiki Knowledge Graph System

A knowledge graph-based wiki system built with Neo4j and FastAPI, designed to manage and explore relationships between articles, authors, topics, and tags.

## Features

- **Graph Database**: Neo4j for efficient relationship modeling and traversal
- **RESTful API**: FastAPI with automatic OpenAPI documentation
- **Rich Data Model**: Articles, Authors, Topics, and Tags with relationships
- **Docker Support**: Complete containerized environment
- **Automated Setup**: Makefile commands for easy development
- **Testing**: Comprehensive test suite with pytest
- **Sample Data**: Pre-configured seed data for testing

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│   Client    │────▶│   FastAPI    │────▶│    Neo4j     │
│  (Browser)  │     │     API      │     │   Database   │
└─────────────┘     └──────────────┘     └──────────────┘
                           │
                           ▼
                    ┌──────────────┐
                    │   Services   │
                    │   (Business  │
                    │    Logic)    │
                    └──────────────┘
```

## Data Model

### Node Types

- **Article**: Content pieces with title, content, views, timestamps
- **Author**: Content creators with name, email, bio
- **Topic**: Hierarchical categories with levels
- **Tag**: Classification labels with usage counts

### Relationships

- `AUTHORED_BY`: Article → Author
- `BELONGS_TO`: Article → Topic
- `TAGGED_WITH`: Article → Tag
- `PARENT_OF`: Topic → Topic (hierarchical)
- `RELATED_TO`: Article → Article (similarity)

## Prerequisites

- Docker & Docker Compose
- Python 3.11+ (for local development)
- Make (optional, for convenience commands)

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/wiki-knowledge-graph.git
cd wiki-knowledge-graph
```

### 2. Start with Docker

```bash
# Start all services
make docker-up

# Or without make:
docker-compose up -d
```

### 3. Initialize Database

Wait ~10 seconds for services to start, then:

```bash
# Initialize schema
make schema

# Load sample data
make seed

# Or without make:
python scripts/init_schema.py
python scripts/seed_data.py
```

### 4. Access Services

- **API Documentation**: http://localhost:8000/docs
- **Neo4j Browser**: http://localhost:7474
  - Username: `neo4j`
  - Password: `password123`
- **Jupyter Notebook**: http://localhost:8888

## Development Setup

### Local Development (without Docker)

```bash
# Create virtual environment
make setup
source .venv/bin/activate

# Install dependencies
make install

# Copy environment variables
cp .env.example .env

# Start Neo4j separately (via Docker or local install)
docker run -d \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password123 \
  neo4j:5.16.0

# Initialize and seed
make schema
make seed

# Run API locally
make run
```

## API Endpoints

### Health Check

```
GET /api/health - Check API and database status
```

### Articles

```
POST   /api/articles/          - Create article
GET    /api/articles/          - List articles (paginated)
GET    /api/articles/{id}      - Get article by ID
PUT    /api/articles/{id}      - Update article
DELETE /api/articles/{id}      - Delete article
```

### Authors

```
POST   /api/authors/           - Create author
GET    /api/authors/           - List authors (paginated)
GET    /api/authors/{id}       - Get author by ID
PUT    /api/authors/{id}       - Update author
DELETE /api/authors/{id}       - Delete author
```

### Topics

```
POST   /api/topics/            - Create topic
GET    /api/topics/            - List topics (paginated)
GET    /api/topics/{id}        - Get topic by ID
PUT    /api/topics/{id}        - Update topic
DELETE /api/topics/{id}        - Delete topic
```

## Example Usage

### Create an Author

```bash
curl -X POST http://localhost:8000/api/authors/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "bio": "Software engineer and writer"
  }'
```

### Create an Article

```bash
curl -X POST http://localhost:8000/api/articles/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Introduction to Graph Databases",
    "content": "Graph databases are...",
    "author_id": "author-uuid-here",
    "topic_ids": ["topic-uuid-here"],
    "tag_names": ["database", "tutorial"]
  }'
```

### List Articles

```bash
curl http://localhost:8000/api/articles/?skip=0&limit=10
```

## Makefile Commands

### Setup & Installation
```bash
make setup          # Create virtual environment
make install        # Install dependencies
```

### Development
```bash
make run            # Run FastAPI locally
make schema         # Initialize Neo4j schema
make seed           # Seed database with sample data
```

### Docker
```bash
make docker-build   # Build Docker images
make docker-up      # Start all services
make docker-down    # Stop all services
make docker-logs    # View service logs
make docker-restart # Restart all services
```

### Testing & Quality
```bash
make test           # Run pytest
make lint           # Run pylint
make format         # Format code with black
make coverage       # Run tests with coverage
```

### Utilities
```bash
make clean          # Remove cache files
make tree           # Show project structure
make help           # Show all commands
```

## Testing

```bash
# Run all tests
make test

# Run with coverage
make coverage

# Run specific test file
pytest tests/test_articles.py -v
```

## Project Structure

```
wiki-knowledge-graph/
├── app/
│   ├── database/
│   │   ├── __init__.py
│   │   └── neo4j_connection.py    # Database connection
│   ├── models/
│   │   ├── __init__.py
│   │   ├── article.py             # Article models
│   │   ├── author.py              # Author models
│   │   ├── topic.py               # Topic models
│   │   └── tag.py                 # Tag models
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── articles.py            # Article endpoints
│   │   ├── authors.py             # Author endpoints
│   │   ├── topics.py              # Topic endpoints
│   │   └── health.py              # Health check
│   ├── services/
│   │   ├── __init__.py
│   │   ├── article_service.py     # Article business logic
│   │   ├── author_service.py      # Author business logic
│   │   └── topic_service.py       # Topic business logic
│   ├── __init__.py
│   └── main.py                    # FastAPI application
├── scripts/
│   ├── init_schema.py             # Schema initialization
│   └── seed_data.py               # Sample data seeding
├── tests/
│   ├── __init__.py
│   ├── conftest.py                # Test configuration
│   ├── test_health.py             # Health tests
│   ├── test_articles.py           # Article tests
│   ├── test_authors.py            # Author tests
│   └── test_topics.py             # Topic tests
├── .env.example                   # Environment template
├── .gitignore                     # Git ignore rules
├── .pylintrc                      # Pylint configuration
├── docker-compose.yml             # Docker services
├── Dockerfile                     # API container
├── Makefile                       # Automation commands
├── README.md                      # This file
└── requirements.txt               # Python dependencies
```

## Environment Variables

See `.env.example` for all available configuration options:

```env
# Neo4j Configuration
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password123

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_TITLE=Wiki Knowledge Graph API
API_VERSION=1.0.0

# Application Settings
DEBUG=True
LOG_LEVEL=INFO
```

## Sample Cypher Queries

### Find Articles by Topic

```cypher
MATCH (a:Article)-[:BELONGS_TO]->(t:Topic {name: 'Machine Learning'})
RETURN a.title, a.views
ORDER BY a.views DESC
LIMIT 10
```

### Find Related Articles

```cypher
MATCH (a1:Article {title: 'Introduction to Machine Learning'})-[:RELATED_TO]->(a2:Article)
RETURN a2.title, a2.views
```

### Find Author's Articles

```cypher
MATCH (a:Article)-[:AUTHORED_BY]->(au:Author {name: 'Alice Johnson'})
RETURN a.title, a.created_at
ORDER BY a.created_at DESC
```

### Topic Hierarchy

```cypher
MATCH path = (parent:Topic)-[:PARENT_OF*]->(child:Topic)
WHERE parent.level = 0
RETURN path
```

## Troubleshooting

### Neo4j Connection Issues

```bash
# Check Neo4j is running
docker ps | grep neo4j

# View Neo4j logs
docker logs wiki_neo4j

# Restart Neo4j
docker restart wiki_neo4j
```

### API Not Starting

```bash
# Check API logs
docker logs wiki_api

# Verify environment variables
docker exec wiki_api env | grep NEO4J
```

### Database Not Initialized

```bash
# Re-initialize schema
make schema

# Re-seed data
make seed
```

## Performance Considerations

- **Indexes**: Created on frequently queried fields (title, created_at, etc.)
- **Constraints**: Unique constraints on IDs and emails
- **Full-text Search**: Enabled on article titles and content
- **Connection Pool**: Configured for 50 concurrent connections
- **Pagination**: All list endpoints support skip/limit

## Future Enhancements (Phase 2)

- Advanced search with filters
- Article recommendations based on graph similarity
- User authentication and authorization
- Real-time collaboration features
- Enhanced analytics dashboard
- GraphQL API support
- Elasticsearch integration

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Acknowledgments

- FastAPI for the excellent web framework
- Neo4j for graph database capabilities
- Docker for containerization
- The Python community for amazing tools and libraries

## Support

For issues and questions:
- Create an issue on GitHub
- Check the API documentation at `/docs`
- Review Neo4j Browser for data exploration

---

**Built with ❤️ using FastAPI and Neo4j**
