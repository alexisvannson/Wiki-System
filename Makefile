.PHONY: help setup install run docker-build docker-up docker-down test lint format clean schema seed docker-logs

# Configuration
TAG ?= wiki-api:latest
COMPOSE_FILE = docker-compose.yml

help:
	@echo "🛠️  Wiki Knowledge Graph - Available Commands:"
	@echo ""
	@echo "Setup & Installation:"
	@echo "  make setup          Create venv and install dependencies"
	@echo "  make install        Install/update requirements"
	@echo ""
	@echo "Development:"
	@echo "  make run            Run FastAPI locally (port 8000)"
	@echo "  make schema         Initialize Neo4j schema"
	@echo "  make seed           Seed database with sample data"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build   Build Docker images"
	@echo "  make docker-up      Start all services"
	@echo "  make docker-down    Stop all services"
	@echo "  make docker-logs    View service logs"
	@echo "  make docker-restart Restart all services"
	@echo ""
	@echo "Testing & Quality:"
	@echo "  make test           Run pytest"
	@echo "  make lint           Run pylint"
	@echo "  make format         Format code with black"
	@echo "  make coverage       Run tests with coverage report"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean          Remove cache files"
	@echo "  make tree           Show project structure"

setup:
	@echo "📦 Setting up project..."
	python3 -m venv .venv
	@echo "✅ Virtual environment created"
	@echo "👉 Activate with: source .venv/bin/activate"
	@echo "👉 Then run: make install"

install:
	@echo "📥 Installing dependencies..."
	pip install --upgrade pip
	pip install -r requirements.txt
	@echo "✅ Dependencies installed"

run:
	@echo "🚀 Starting FastAPI server..."
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

schema:
	@echo "🔧 Initializing Neo4j schema..."
	python scripts/init_schema.py

seed:
	@echo "🌱 Seeding database..."
	python scripts/seed_data.py

docker-build:
	@echo "🐳 Building Docker images..."
	docker-compose -f $(COMPOSE_FILE) build

docker-up:
	@echo "🐳 Starting Docker services..."
	docker-compose -f $(COMPOSE_FILE) up -d
	@echo "✅ Services started"
	@echo ""
	@echo "📊 Neo4j Browser: http://localhost:7474"
	@echo "   Username: neo4j"
	@echo "   Password: password123"
	@echo ""
	@echo "📚 API Docs: http://localhost:8000/docs"
	@echo "📓 Jupyter: http://localhost:8888"
	@echo ""
	@echo "Wait a few seconds for services to initialize, then run:"
	@echo "  make schema  - to initialize the database schema"
	@echo "  make seed    - to load sample data"

docker-down:
	@echo "🛑 Stopping Docker services..."
	docker-compose -f $(COMPOSE_FILE) down

docker-logs:
	@echo "📋 Viewing service logs..."
	docker-compose -f $(COMPOSE_FILE) logs -f

docker-restart:
	@echo "🔄 Restarting services..."
	make docker-down
	make docker-up

test:
	@echo "🧪 Running tests..."
	pytest tests/ -v

lint:
	@echo "🔍 Running pylint..."
	pylint app/ --rcfile=.pylintrc || true

format:
	@echo "✨ Formatting code..."
	black app/ tests/ scripts/ --line-length 120

coverage:
	@echo "📊 Running tests with coverage..."
	pytest tests/ --cov=app --cov-report=html --cov-report=term

clean:
	@echo "🧹 Cleaning cache files..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ipynb_checkpoints" -exec rm -rf {} + 2>/dev/null || true
	@echo "✅ Cache cleaned"

tree:
	@echo "📁 Project structure:"
	@tree -L 3 -I 'node_modules|dist|.git|.venv|__pycache__|htmlcov' 2>/dev/null || \
	 find . -maxdepth 3 -type d -not -path '*/\.*' -not -path '*/__pycache__*' | sort
