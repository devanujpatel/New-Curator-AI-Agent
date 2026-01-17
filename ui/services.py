"""
Service initialization for the News Curator Dashboard.
"""

from news_data.db import articles as arcs, database
from news_data.db.feedback import FeedbackDB
from news_data.ranker import embedder as embedder_module
from news_data.ranker import graph_handler as graph_handler_module
from ui.config import NEO4J_CONFIG, DB_CONFIG


class ServiceManager:
    """Manages all service instances for the application."""
    
    def __init__(self):
        """Initialize all services."""
        self.db = database.Database(article_collection=DB_CONFIG["article_collection"])
        self.articles_db = arcs.ArticleDB(self.db)
        self.feedback_db = FeedbackDB(self.db)
        self.embedder = embedder_module.EmbeddingService()
        self.graph_handler = graph_handler_module.Neo4jGraphHandler(
            NEO4J_CONFIG["uri"],
            NEO4J_CONFIG["user"],
            NEO4J_CONFIG["password"],
            NEO4J_CONFIG["database"]
        )


# Global service manager instance
_services = None


def get_services() -> ServiceManager:
    """Get or create the service manager instance."""
    global _services
    if _services is None:
        _services = ServiceManager()
    return _services
