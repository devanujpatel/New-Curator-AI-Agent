from sentence_transformers import SentenceTransformer
from news_data.analytics import track_performance

class EmbeddingService:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def get_text_embedding(self, text):
        return self.model.encode(text, convert_to_numpy=True).tolist()

    @track_performance(
        metadata_extractor=lambda result: {"text_length": len(result) if isinstance(result, list) else 0}
    )
    def get_article_embedding(self, article):
        title = article.get("title") or ""  # fallback to empty string
        description = article.get("description") or ""  # fallback to empty string
        notes = article.get("notes") or ""
        text = f"{title} {description} {notes}".strip()

        return self.get_text_embedding(text)