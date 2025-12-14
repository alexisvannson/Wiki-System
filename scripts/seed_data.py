"""Seed the database with sample data."""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import uuid
from datetime import datetime, timedelta
import random
from app.database.neo4j_connection import neo4j_conn


# Sample data
SAMPLE_AUTHORS = [
    {"name": "Alice Johnson", "email": "alice@example.com", "bio": "AI researcher specializing in deep learning"},
    {"name": "Bob Smith", "email": "bob@example.com", "bio": "Data scientist with focus on analytics"},
    {"name": "Carol White", "email": "carol@example.com", "bio": "ML engineer building production systems"},
    {"name": "David Brown", "email": "david@example.com", "bio": "Software architect and systems designer"},
    {"name": "Eve Davis", "email": "eve@example.com", "bio": "Technical writer and documentation specialist"},
]

SAMPLE_TOPICS = [
    {"name": "Machine Learning", "description": "ML algorithms and techniques", "level": 0},
    {"name": "Deep Learning", "description": "Neural networks and deep architectures", "level": 1, "parent": "Machine Learning"},
    {"name": "Natural Language Processing", "description": "Text processing and understanding", "level": 1, "parent": "Machine Learning"},
    {"name": "Computer Vision", "description": "Image and video processing", "level": 1, "parent": "Machine Learning"},
    {"name": "Data Science", "description": "Data analysis and statistics", "level": 0},
    {"name": "Data Visualization", "description": "Visual data representation", "level": 1, "parent": "Data Science"},
    {"name": "Statistical Analysis", "description": "Statistical methods and inference", "level": 1, "parent": "Data Science"},
    {"name": "Software Engineering", "description": "Software development practices", "level": 0},
    {"name": "DevOps", "description": "Development operations and CI/CD", "level": 1, "parent": "Software Engineering"},
    {"name": "Cloud Computing", "description": "Cloud infrastructure and services", "level": 1, "parent": "Software Engineering"},
]

SAMPLE_TAGS = [
    "python", "tutorial", "beginner", "advanced", "research",
    "best-practices", "case-study", "example", "comparison", "review",
    "neural-networks", "algorithms", "data-structures", "optimization"
]

SAMPLE_ARTICLES = [
    {
        "title": "Introduction to Machine Learning",
        "content": "Machine learning is a subset of artificial intelligence that focuses on building systems that learn from data. This comprehensive guide covers fundamental concepts including supervised learning, unsupervised learning, and reinforcement learning. We explore various algorithms such as decision trees, random forests, and support vector machines.",
        "topics": ["Machine Learning"],
        "tags": ["python", "tutorial", "beginner"]
    },
    {
        "title": "Deep Learning Fundamentals",
        "content": "Deep learning uses neural networks with multiple layers to learn hierarchical representations of data. This article explores the architecture of neural networks, backpropagation, gradient descent, and modern techniques like dropout and batch normalization. We also discuss popular frameworks like TensorFlow and PyTorch.",
        "topics": ["Deep Learning"],
        "tags": ["tutorial", "advanced", "neural-networks"]
    },
    {
        "title": "Natural Language Processing with Transformers",
        "content": "Transformers have revolutionized NLP by introducing attention mechanisms that allow models to process entire sequences simultaneously. This article covers BERT, GPT, and other transformer-based models, their architectures, and applications in text classification, translation, and generation.",
        "topics": ["Natural Language Processing"],
        "tags": ["advanced", "research", "neural-networks"]
    },
    {
        "title": "Computer Vision Basics",
        "content": "Computer vision enables machines to interpret and understand visual information from the world. This guide covers image processing fundamentals, convolutional neural networks (CNNs), object detection, and image segmentation. Practical examples include face recognition and autonomous vehicle perception.",
        "topics": ["Computer Vision"],
        "tags": ["tutorial", "beginner", "example"]
    },
    {
        "title": "Data Visualization Best Practices",
        "content": "Effective data visualization transforms complex datasets into clear, actionable insights. This article explores principles of good visualization design, common chart types, color theory, and tools like Matplotlib, Seaborn, and Plotly. Learn how to choose the right visualization for your data.",
        "topics": ["Data Visualization"],
        "tags": ["best-practices", "tutorial", "python"]
    },
    {
        "title": "Statistical Analysis for Data Science",
        "content": "Statistical analysis provides the foundation for data-driven decision making. This comprehensive guide covers hypothesis testing, p-values, confidence intervals, regression analysis, and common statistical tests. Practical examples demonstrate how to apply these concepts using Python and R.",
        "topics": ["Statistical Analysis"],
        "tags": ["tutorial", "data-structures", "beginner"]
    },
    {
        "title": "DevOps and Continuous Integration",
        "content": "DevOps practices streamline software development and deployment. This article covers CI/CD pipelines, containerization with Docker, orchestration with Kubernetes, infrastructure as code, and monitoring. Learn how to build automated deployment pipelines for modern applications.",
        "topics": ["DevOps"],
        "tags": ["best-practices", "tutorial", "advanced"]
    },
    {
        "title": "Cloud Computing Architecture",
        "content": "Cloud computing provides scalable infrastructure for modern applications. This guide explores AWS, Azure, and Google Cloud Platform, covering compute services, storage solutions, networking, and security. Learn architectural patterns for building resilient cloud-native applications.",
        "topics": ["Cloud Computing"],
        "tags": ["best-practices", "advanced", "example"]
    },
    {
        "title": "Neural Network Optimization Techniques",
        "content": "Optimizing neural networks is crucial for achieving state-of-the-art performance. This article covers advanced optimization algorithms like Adam, RMSprop, and learning rate schedules. We also discuss regularization techniques, batch normalization, and hyperparameter tuning strategies.",
        "topics": ["Deep Learning"],
        "tags": ["advanced", "optimization", "research"]
    },
    {
        "title": "Python for Data Science",
        "content": "Python has become the de facto language for data science. This comprehensive tutorial covers NumPy for numerical computing, Pandas for data manipulation, Matplotlib for visualization, and Scikit-learn for machine learning. Includes practical examples and best practices.",
        "topics": ["Data Science"],
        "tags": ["python", "tutorial", "beginner"]
    },
    {
        "title": "Reinforcement Learning Applications",
        "content": "Reinforcement learning enables agents to learn optimal behaviors through interaction with environments. This article explores Q-learning, policy gradients, and actor-critic methods. Applications include game playing, robotics, and resource management.",
        "topics": ["Machine Learning"],
        "tags": ["advanced", "research", "algorithms"]
    },
    {
        "title": "Software Design Patterns",
        "content": "Design patterns provide reusable solutions to common software design problems. This guide covers creational, structural, and behavioral patterns including Singleton, Factory, Observer, and Strategy patterns. Examples demonstrate implementation in Python and best practices.",
        "topics": ["Software Engineering"],
        "tags": ["best-practices", "tutorial", "advanced"]
    },
]


def create_authors():
    """Create author nodes."""
    print("📝 Creating authors...")
    author_ids = {}

    for author in SAMPLE_AUTHORS:
        author_id = str(uuid.uuid4())
        query = """
        CREATE (a:Author {
            id: $id,
            name: $name,
            email: $email,
            bio: $bio,
            joined_at: datetime()
        })
        RETURN a.id as id
        """
        neo4j_conn.execute_query(query, {
            "id": author_id,
            "name": author["name"],
            "email": author["email"],
            "bio": author["bio"]
        })
        author_ids[author["name"]] = author_id
        print(f"  ✅ Created author: {author['name']}")

    return author_ids


def create_topics():
    """Create topic nodes and hierarchies."""
    print("\n📚 Creating topics...")
    topic_ids = {}

    # Create parent topics first
    for topic in [t for t in SAMPLE_TOPICS if t["level"] == 0]:
        topic_id = str(uuid.uuid4())
        query = """
        CREATE (t:Topic {
            id: $id,
            name: $name,
            description: $description,
            level: $level
        })
        RETURN t.id as id
        """
        neo4j_conn.execute_query(query, {
            "id": topic_id,
            "name": topic["name"],
            "description": topic["description"],
            "level": topic["level"]
        })
        topic_ids[topic["name"]] = topic_id
        print(f"  ✅ Created topic: {topic['name']}")

    # Create child topics and relationships
    for topic in [t for t in SAMPLE_TOPICS if t["level"] > 0]:
        topic_id = str(uuid.uuid4())
        query = """
        CREATE (t:Topic {
            id: $id,
            name: $name,
            description: $description,
            level: $level
        })
        WITH t
        MATCH (parent:Topic {name: $parent_name})
        CREATE (parent)-[:PARENT_OF]->(t)
        RETURN t.id as id
        """
        neo4j_conn.execute_query(query, {
            "id": topic_id,
            "name": topic["name"],
            "description": topic["description"],
            "level": topic["level"],
            "parent_name": topic["parent"]
        })
        topic_ids[topic["name"]] = topic_id
        print(f"  ✅ Created subtopic: {topic['name']}")

    return topic_ids


def create_tags():
    """Create tag nodes."""
    print("\n🏷️  Creating tags...")
    tag_ids = {}

    for tag_name in SAMPLE_TAGS:
        tag_id = str(uuid.uuid4())
        query = """
        CREATE (t:Tag {
            id: $id,
            name: $name,
            usage_count: 0
        })
        RETURN t.id as id
        """
        neo4j_conn.execute_query(query, {
            "id": tag_id,
            "name": tag_name
        })
        tag_ids[tag_name] = tag_id
        print(f"  ✅ Created tag: {tag_name}")

    return tag_ids


def create_articles(author_ids, topic_ids, tag_ids):
    """Create article nodes and relationships."""
    print("\n📄 Creating articles...")
    article_ids = []

    for article in SAMPLE_ARTICLES:
        article_id = str(uuid.uuid4())

        # Randomly select an author
        author_name = random.choice(list(author_ids.keys()))
        author_id = author_ids[author_name]

        # Create article
        created_at = datetime.now() - timedelta(days=random.randint(1, 365))
        query = """
        CREATE (a:Article {
            id: $id,
            title: $title,
            content: $content,
            created_at: $created_at,
            updated_at: $created_at,
            views: $views
        })
        WITH a
        MATCH (author:Author {id: $author_id})
        CREATE (a)-[:AUTHORED_BY]->(author)
        RETURN a.id as id
        """
        neo4j_conn.execute_query(query, {
            "id": article_id,
            "title": article["title"],
            "content": article["content"],
            "created_at": created_at,
            "author_id": author_id,
            "views": random.randint(10, 1000)
        })

        # Link to topics
        for topic_name in article["topics"]:
            if topic_name in topic_ids:
                query = """
                MATCH (a:Article {id: $article_id})
                MATCH (t:Topic {id: $topic_id})
                CREATE (a)-[:BELONGS_TO]->(t)
                """
                neo4j_conn.execute_query(query, {
                    "article_id": article_id,
                    "topic_id": topic_ids[topic_name]
                })

        # Link to tags
        for tag_name in article["tags"]:
            if tag_name in tag_ids:
                query = """
                MATCH (a:Article {id: $article_id})
                MATCH (t:Tag {name: $tag_name})
                CREATE (a)-[:TAGGED_WITH]->(t)
                SET t.usage_count = t.usage_count + 1
                """
                neo4j_conn.execute_query(query, {
                    "article_id": article_id,
                    "tag_name": tag_name
                })

        article_ids.append(article_id)
        print(f"  ✅ Created article: {article['title']}")

    return article_ids


def create_related_articles(article_ids):
    """Create RELATED_TO relationships between articles."""
    print("\n🔗 Creating article relationships...")

    # Create some random relationships
    relationships_created = 0
    for _ in range(min(len(article_ids) * 2, 20)):  # Create up to 20 relationships
        article1 = random.choice(article_ids)
        article2 = random.choice([a for a in article_ids if a != article1])

        query = """
        MATCH (a1:Article {id: $id1})
        MATCH (a2:Article {id: $id2})
        CREATE (a1)-[:RELATED_TO {strength: $strength}]->(a2)
        """
        try:
            neo4j_conn.execute_query(query, {
                "id1": article1,
                "id2": article2,
                "strength": round(random.uniform(0.5, 1.0), 2)
            })
            relationships_created += 1
        except:
            pass  # Skip if relationship already exists

    print(f"  ✅ Created {relationships_created} article relationships")


def main():
    """Execute data seeding."""
    print("🌱 Seeding database with sample data...\n")

    # Verify connection
    if not neo4j_conn.verify_connectivity():
        print("❌ Failed to connect to Neo4j")
        return

    # Clear existing data (optional)
    print("🗑️  Clearing existing data...")
    neo4j_conn.execute_query("MATCH (n) DETACH DELETE n")
    print("  ✅ Database cleared\n")

    # Create data
    author_ids = create_authors()
    topic_ids = create_topics()
    tag_ids = create_tags()
    article_ids = create_articles(author_ids, topic_ids, tag_ids)
    create_related_articles(article_ids)

    # Statistics
    stats_query = """
    MATCH (a:Article) WITH count(a) as articles
    MATCH (au:Author) WITH articles, count(au) as authors
    MATCH (t:Topic) WITH articles, authors, count(t) as topics
    MATCH (tag:Tag) WITH articles, authors, topics, count(tag) as tags
    MATCH ()-[r]->() WITH articles, authors, topics, tags, count(r) as relationships
    RETURN articles, authors, topics, tags, relationships
    """
    stats = neo4j_conn.execute_query(stats_query)[0]

    print("\n✨ Seeding complete!")
    print(f"\n📊 Database Statistics:")
    print(f"  - Articles: {stats['articles']}")
    print(f"  - Authors: {stats['authors']}")
    print(f"  - Topics: {stats['topics']}")
    print(f"  - Tags: {stats['tags']}")
    print(f"  - Relationships: {stats['relationships']}")

    neo4j_conn.close()


if __name__ == "__main__":
    main()
