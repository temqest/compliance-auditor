try:
    from sentence_transformers import SentenceTransformer
    from config.settings import settings
    
    # Load model globally so Celery worker doesn't reload it per task
    _model = SentenceTransformer(settings.embedding_model)
    
    def generate_embeddings(texts: list[str]) -> list[list[float]]:
        """Generates embeddings for a list of strings."""
        if not texts:
            return []
        embeddings = _model.encode(texts)
        return embeddings.tolist()
        
except ImportError:
    def generate_embeddings(texts: list[str]) -> list[list[float]]:
        # Mock embeddings if sentence-transformers isn't installed
        # Returns 384-dimensional zeros (matching MiniLM)
        return [[0.0] * 384 for _ in texts]
