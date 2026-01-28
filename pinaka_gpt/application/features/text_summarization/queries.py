# pinaka-gpt/application/features/text_summarization/queries.py
"""
Queries for the Text Summarization feature.
"""
from pinaka_gpt.infrastructure.ai.llm_service import LLMService

class SummarizeQuery:
    """
    Query to get a summary of a text.
    """
    def __init__(self):
        self.llm_service = LLMService("text_summarization")

    def execute(self, text: str) -> str:
        """
        Executes the query.
        """
        return self.llm_service.get_summary(text)
