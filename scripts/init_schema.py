"""Initialize Neo4j graph schema with constraints and indexes."""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database.neo4j_connection import neo4j_conn


def create_constraints():
    """Create uniqueness constraints for nodes."""
    constraints = [
        # Article constraints
        """
        CREATE CONSTRAINT article_id IF NOT EXISTS
        FOR (a:Article) REQUIRE a.id IS UNIQUE
        """,

        # Author constraints
        """
        CREATE CONSTRAINT author_id IF NOT EXISTS
        FOR (a:Author) REQUIRE a.id IS UNIQUE
        """,
        """
        CREATE CONSTRAINT author_email IF NOT EXISTS
        FOR (a:Author) REQUIRE a.email IS UNIQUE
        """,

        # Topic constraints
        """
        CREATE CONSTRAINT topic_id IF NOT EXISTS
        FOR (t:Topic) REQUIRE t.id IS UNIQUE
        """,

        # Tag constraints
        """
        CREATE CONSTRAINT tag_id IF NOT EXISTS
        FOR (t:Tag) REQUIRE t.id IS UNIQUE
        """,
        """
        CREATE CONSTRAINT tag_name IF NOT EXISTS
        FOR (t:Tag) REQUIRE t.name IS UNIQUE
        """
    ]

    for constraint in constraints:
        try:
            neo4j_conn.execute_query(constraint)
            print(f"✅ Created constraint")
        except Exception as e:
            print(f"⚠️  Constraint may already exist: {e}")


def create_indexes():
    """Create indexes for frequently queried properties."""
    indexes = [
        # Article indexes
        """
        CREATE INDEX article_title IF NOT EXISTS
        FOR (a:Article) ON (a.title)
        """,
        """
        CREATE INDEX article_created IF NOT EXISTS
        FOR (a:Article) ON (a.created_at)
        """,
        """
        CREATE INDEX article_views IF NOT EXISTS
        FOR (a:Article) ON (a.views)
        """,

        # Author indexes
        """
        CREATE INDEX author_name IF NOT EXISTS
        FOR (a:Author) ON (a.name)
        """,

        # Topic indexes
        """
        CREATE INDEX topic_name IF NOT EXISTS
        FOR (t:Topic) ON (t.name)
        """,

        # Full-text search indexes
        """
        CREATE FULLTEXT INDEX article_search IF NOT EXISTS
        FOR (a:Article) ON EACH [a.title, a.content]
        """,
        """
        CREATE FULLTEXT INDEX topic_search IF NOT EXISTS
        FOR (t:Topic) ON EACH [t.name, t.description]
        """
    ]

    for index in indexes:
        try:
            neo4j_conn.execute_query(index)
            print(f"✅ Created index")
        except Exception as e:
            print(f"⚠️  Index may already exist: {e}")


def main():
    """Execute schema initialization."""
    print("🔧 Initializing Neo4j schema...")

    # Verify connection
    if not neo4j_conn.verify_connectivity():
        print("❌ Failed to connect to Neo4j")
        return

    print("\n📋 Creating constraints...")
    create_constraints()

    print("\n📊 Creating indexes...")
    create_indexes()

    print("\n✨ Schema initialization complete!")
    neo4j_conn.close()


if __name__ == "__main__":
    main()
