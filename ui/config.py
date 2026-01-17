"""
Configuration constants for the News Curator Dashboard UI.
"""

# Article fetching configuration
DEFAULT_FETCH_CONFIG = {
    "country": "us",
    "categories": ["business"],
    "page_size": 50
}

# Pagination configuration
ARTICLES_PER_PAGE = 10

# Neo4j connection configuration
NEO4J_CONFIG = {
    "uri": "neo4j://127.0.0.1:7687",
    "user": "neo4j",
    "password": "mypassword123",
    "database": "neo4j"
}

# Database configuration
DB_CONFIG = {
    "article_collection": "all_articles_layered"
}

# Reaction options
REACTION_OPTIONS = [("❤️", "love"), ("👍", "like"), ("👎", "dislike")]
