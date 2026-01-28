# pinaka-gpt/infrastructure/ai/llm_service.py
"""
Service for interacting with the Large Language Model.
"""
import time
from openai import OpenAI
from pinaka_gpt.config import MODELS, FEATURE_CONFIG
from foundry_local import FoundryLocalManager

class LLMService:
    """
    Service for interacting with the LLM.
    """
    def __init__(self, feature_name: str = "small_llm_chat"):
        feature_config = FEATURE_CONFIG.get(feature_name, {})
        model_name = feature_config.get("default_model")
        if not model_name:
            raise ValueError(f"No default model configured for feature: {feature_name}")

        model_config = MODELS.get(model_name)
        if not model_config:
            raise ValueError(f"Model '{model_name}' not found in configuration.")

        provider = model_config.get("provider")

        if provider == "foundry_local":
            alias = model_config.get("id")
            if not alias:
                raise ValueError(f"Model '{model_name}' is missing 'id' for foundry_local provider.")
            
            # This will start the Foundry Local service if not running and load the model.
            manager = FoundryLocalManager(alias)
            
            self.client = OpenAI(
                base_url=manager.endpoint,
                api_key=manager.api_key  # API key is not required for local usage
            )
            self.model_name = manager.get_model_info(alias).id
        else:
            # Default to existing logic for other providers or when provider is not specified
            self.client = OpenAI(
                base_url=model_config["api_base"],
                api_key=model_config["api_key"],
            )
            self.model_name = model_config["model_name"]

    def get_chat_response(self, prompt: str) -> dict:
        """
        Gets a chat response from the LLM.
        """
        try:
            start_time = time.time()
            completion = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": prompt},
                ],
            )
            end_time = time.time()
            
            response_time = end_time - start_time
            response = completion.choices[0].message.content
            usage = completion.usage
            
            return {
                "response": response,
                "usage": usage,
                "response_time": response_time
            }

        except Exception as e:
            return {
                "response": f"An error occurred: {e}",
                "usage": None,
                "response_time": 0
            }

    def get_translation(self, text: str, target_language: str) -> str:
        """
        Gets a translation from the LLM.
        """
        prompt = f"Translate the following text to {target_language}:\n\n{text}"
        try:
            completion = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "You are a translation expert."},
                    {"role": "user", "content": prompt},
                ],
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"An error occurred: {e}"
            
    def get_summary(self, text: str) -> str:
        """
        Gets a summary from the LLM.
        """
        prompt = f"Please summarize the following text:\n\n{text}"
        try:
            completion = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "You are a summarization expert."},
                    {"role": "user", "content": prompt},
                ],
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"An error occurred: {e}"

    def get_code_explanation(self, code: str) -> str:
        """
        Gets a code explanation from the LLM.
        """
        prompt = f"Please explain the following code snippet:\n\n```\n{code}\n```"
        try:
            completion = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "You are a code explanation expert."},
                    {"role": "user", "content": prompt},
                ],
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"An error occurred: {e}"