# pinaka-gpt/application/features/code_explainer/queries.py
"""
Queries for the Code Explainer feature.
"""
from pinaka_gpt.infrastructure.ai.llm_service import LLMService

class ExplainCodeQuery:
    """
    Query to get an explanation of a code snippet.
    """
    def __init__(self):
        self.llm_service = LLMService("code_explainer")

    def execute(self, code: str) -> str:
        """
        Executes the query.
        """
        return self.llm_service.get_code_explanation(code)
