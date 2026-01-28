# pinaka-gpt/application/features/small_llm_chat/queries.py
"""
Queries for the Small LLM Chat feature.
"""
from pinaka_gpt.infrastructure.ai.llm_service import LLMService

class ChatQuery:
    """
    Query to get a response from the chat.
    """
    def __init__(self):
        self.llm_service = LLMService()

    def execute(self, prompt: str, file_path: str = "c:\\Users\\sarle\\Documents\\PinakaGPT\\pinaka_gpt\\config.py") -> str:
        """
        Executes the query.
        """
        # In a real application, this would fetch the response from the AI model.
        result = self.llm_service.get_chat_response(prompt)
        response = result["response"]
        usage = result["usage"]
        response_time = result["response_time"]

        if usage:
            output_tokens = usage.completion_tokens
            tokens_per_second = output_tokens / response_time if response_time > 0 else 0

            response += f"\n\nOutput No of Tokens: {output_tokens}"
            response += f"\nTokens/Second: {tokens_per_second:.2f}"
            response += f"\nCurrent File Path: {file_path}"
        
        return response
