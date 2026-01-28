# pinaka-gpt/application/features/file_summarization/queries.py
"""
Queries for the File Summarization feature.
"""
from pinaka_gpt.infrastructure.ai.llm_service import LLMService

class FileSummarizeQuery:
    """
    Query to get a summary of a file.
    """
    def __init__(self):
        self.llm_service = LLMService("file_summarization")

    def execute(self, file_content: str) -> str:
        """
        Executes the query.
        """
        return self.llm_service.get_summary(file_content)
