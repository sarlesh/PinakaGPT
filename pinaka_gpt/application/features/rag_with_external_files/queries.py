# pinaka-gpt/application/features/rag_with_external_files/queries.py
"""
Queries for the RAG with External Files feature.
"""
from pinaka_gpt.infrastructure.ai.llm_service import LLMService
from pinaka_gpt.infrastructure.embeddings.embedding_service import EmbeddingService
from pinaka_gpt.infrastructure.embeddings.vector_store_service import VectorStoreService

class RagQuery:
    """
    Query to perform a RAG query.
    """
    def __init__(self):
        self.llm_service = LLMService("rag_with_external_files")
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStoreService()

    def execute(self, files, query_text: str) -> str:
        """
        Executes the query.
        """
        # 1. Read and process the content of the uploaded files
        documents = []
        for file in files:
            content = file.read().decode('utf-8')
            documents.append(content)

        # 2. Create or update the vector store with the documents
        self.vector_store.add_documents(documents)

        # 3. Embed the user's query
        query_embedding = self.embedding_service.embed_query(query_text)

        # 4. Search the vector store for relevant documents
        relevant_docs = self.vector_store.search(query_embedding)

        # 5. Construct a prompt with the relevant documents and the user's query
        prompt = self._build_rag_prompt(query_text, relevant_docs)

        # 6. Get a response from the LLM
        return self.llm_service.get_chat_response(prompt)

    def _build_rag_prompt(self, query: str, context_docs: list) -> str:
        """
        Builds the prompt for the RAG model.
        """
        context = "\n".join(context_docs)
        prompt = (
            "You are a helpful assistant. Use the following documents to answer the question.\n"
            "If the answer is not in the documents, say that you don't know.\n\n"
            f"Documents:\n{context}\n\n"
            f"Question: {query}\n"
            "Answer:"
        )
        return prompt
