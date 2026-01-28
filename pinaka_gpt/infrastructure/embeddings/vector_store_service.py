# pinaka-gpt/infrastructure/embeddings/vector_store_service.py
"""
Service for managing a simple in-memory vector store.
"""
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class VectorStoreService:
    """
    A simple in-memory vector store.
    """
    def __init__(self):
        self.documents = []
        self.vectors = []
        self.embedding_service = None # Lazy loaded

    def add_documents(self, documents: list):
        """
        Adds documents to the vector store.
        """
        if not self.embedding_service:
            from pinaka_gpt.infrastructure.embeddings.embedding_service import EmbeddingService
            self.embedding_service = EmbeddingService()

        self.documents.extend(documents)
        new_vectors = self.embedding_service.embed_documents(documents)
        if self.vectors:
            self.vectors = np.vstack([self.vectors, new_vectors])
        else:
            self.vectors = np.array(new_vectors) if new_vectors else []


    def search(self, query_embedding, top_k: int = 3) -> list:
        """
        Searches the vector store for the most similar documents.
        """
        if not self.vectors:
            return []
            
        # Ensure query_embedding is a 2D array for cosine_similarity
        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)

        sim_scores = cosine_similarity(query_embedding, self.vectors)[0]
        
        # Get the indices of the top_k most similar documents
        top_k_indices = np.argsort(sim_scores)[-top_k:][::-1]
        
        return [self.documents[i] for i in top_k_indices]
