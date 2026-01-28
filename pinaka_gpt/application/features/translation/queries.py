# pinaka-gpt/application/features/translation/queries.py
"""
Queries for the Translation feature.
"""
from pinaka_gpt.infrastructure.ai.llm_service import LLMService

class TranslateQuery:
    """
    Query to get a translation of a text.
    """
    def __init__(self):
        self.llm_service = LLMService("translation")

    def execute(self, text: str, target_language: str) -> str:
        """
        Executes the query.
        """
        return self.llm_service.get_translation(text, target_language)
