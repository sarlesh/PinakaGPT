# pinaka-gpt/interfaces/controllers/main_controller.py
"""
Main controller for the Flask application.

This controller routes incoming API requests to the appropriate application
service (CQRS handlers). It acts as the primary entry point from the web
interface to the application's core logic.
"""
from pinaka_gpt.application.features.small_llm_chat.commands import ChatCommand
from pinaka_gpt.application.features.small_llm_chat.queries import ChatQuery
from pinaka_gpt.application.features.text_summarization.commands import SummarizeCommand
from pinaka_gpt.application.features.text_summarization.queries import SummarizeQuery
from pinaka_gpt.application.features.file_summarization.queries import FileSummarizeQuery
from pinaka_gpt.application.features.translation.queries import TranslateQuery
from pinaka_gpt.application.features.image_to_text_summary.queries import OcrSummarizeQuery
from pinaka_gpt.application.features.code_explainer.queries import ExplainCodeQuery
from pinaka_gpt.application.features.rag_with_external_files.queries import RagQuery






class MainController:
    """
    The main controller of the application.
    """

    def handle_chat(self, data):
        """
        Handles the chat request.
        """
        # In a real CQRS application, you would have a command bus
        # and a query bus to dispatch these. For simplicity, we'll
        # instantiate them directly here.
        command = ChatCommand()
        query = ChatQuery()
        # For chat, it's more of a query, but we'll use command as a placeholder
        result = query.execute(data.get("prompt"))
        return {"response": result}

    def handle_summarize(self, data):
        """
        Handles the summarize request.
        """
        command = SummarizeCommand()
        query = SummarizeQuery()
        result = query.execute(data.get("text"))
        return {"summary": result}

    def handle_file_summarize(self, file):
        """
        Handles the file summarize request.
        """
        # In a real app, you might save the file first
        # For now, read it in memory
        file_content = file.read().decode('utf-8')
        query = FileSummarizeQuery()
        result = query.execute(file_content)
        return {"summary": result}

    def handle_translate(self, data):
        """
        Handles the translate request.
        """
        query = TranslateQuery()
        result = query.execute(data.get("text"), data.get("language"))
        return {"translated_text": result}

    def handle_ocr_summarize(self, file):
        """
        Handles the ocr and summarize request.
        """
        query = OcrSummarizeQuery()
        # The 'file' object from Flask is a FileStorage object.
        # We can pass its stream to the query handler.
        result = query.execute(file.stream)
        return result

    def handle_explain_code(self, data):
        """
        Handles the explain code request.
        """
        query = ExplainCodeQuery()
        result = query.execute(data.get("code"))
        return {"explanation": result}

    def handle_rag_query(self, files, query_text):
        """
        Handles the RAG query request.
        """
        # For RAG, we are dealing with file streams.
        # The query will handle the processing of these streams.
        query = RagQuery()
        result = query.execute(files, query_text)
        return {"answer": result}

