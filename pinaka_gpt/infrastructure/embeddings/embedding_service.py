# pinaka-gpt/infrastructure/embeddings/embedding_service.py
"""
Service for creating text embeddings.
"""
# To use sentence-transformers, you need to install the following package:
# pip install -U sentence-transformers
try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    print("Warning: sentence-transformers not installed. Embedding functionality will be limited.")
    print("Install with: pip install -U sentence-transformers")
    SentenceTransformer = None

from pinaka_gpt.config import FEATURE_CONFIG

class EmbeddingService:
    """
    Service for creating text embeddings using a local model.
    """
    def __init__(self):
        if not SentenceTransformer:
            return
        
        rag_config = FEATURE_CONFIG.get("rag_with_external_files", {})
        model_name = rag_config.get("embedding_model")
        if not model_name:
            raise ValueError("No embedding model configured for RAG feature.")

        self.model = SentenceTransformer(model_name)

    def embed_documents(self, documents: list) -> list:
        """
        Embeds a list of documents.
        """
        if not self.model:
            return []
        return self.model.encode(documents)

    def embed_query(self, query: str):
        """
        Embeds a single query.
        """
        if not self.model:
            return []
        return self.model.encode([query])[0]
