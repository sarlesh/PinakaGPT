# pinaka-gpt/config.py
"""
Centralized configuration for the Pinaka-GPT application.

This file contains all the configuration settings for the application,
including model paths, GPU settings, and other parameters.
By centralizing the configuration, we can easily swap models and
adjust settings without modifying the core application logic.
"""

from typing import Dict, Any

# ==============================================================================
# AI Model Configuration
# ==============================================================================
# This section defines the configuration for the AI models used in the
# application. Each model has a unique key and a dictionary of settings.
#
# To add a new model, simply add a new entry to the MODELS dictionary.
# To change the model used by a feature, update the 'default_model'
# setting in the corresponding feature configuration.
# ==============================================================================

MODELS: Dict[str, Dict[str, Any]] = {
    "phi-4-mini-foundry": {
        "id": "Phi-4-mini-instruct-cuda-gpu:5",
        "provider": "foundry_local",
        "max_tokens": 15000,
    },
    "phi-4-mini": {
        "model_name": "phi-4-mini",
        "model_path": "C:/models/phi-4-mini",  # Example path
        "api_base": "http://localhost:8080/v1", # Microsoft AI Foundry Local API
        "api_key": "not-needed",
        "gpu_settings": {
            "n_gpu_layers": -1,  # -1 to offload all layers to GPU
            "n_ctx": 4096,       # Context window size
        },
    },
    # Add other models here, for example:
    # "llama-3-8b": {
    #     "model_name": "llama-3-8b",
    #     "model_path": "C:/models/llama-3-8b",
    #     "api_base": "http://localhost:8080/v1",
    #     "api_key": "not-needed",
    #     "gpu_settings": {
    #         "n_gpu_layers": -1,
    #         "n_ctx": 8192,
    #     },
    # },
}

# ==============================================================================
# Feature Configuration
# ==============================================================================
# This section defines the configuration for each feature in the application.
# Each feature can be configured with a default model and other settings.
# ==============================================================================

FEATURE_CONFIG: Dict[str, Dict[str, Any]] = {
    "small_llm_chat": {
        "default_model": "phi-4-mini-foundry",
    },
    "text_summarization": {
        "default_model": "phi-4-mini",
    },
    "file_summarization": {
        "default_model": "phi-4-mini",
    },
    "translation": {
        "default_model": "phi-4-mini",
    },
    "image_to_text_summary": {
        "default_model": "phi-4-mini",
        "ocr_language": "en-US",  # Windows OCR language
    },
    "code_explainer": {
        "default_model": "phi-4-mini",
    },
    "rag_with_external_files": {
        "default_model": "phi-4-mini",
        "embedding_model": "all-MiniLM-L6-v2", # Example local embedding model
        "vector_store_path": "C:/data/vector_store",
    },
}

# ==============================================================================
# Application Settings
# ==============================================================================
# General application settings.
# ==============================================================================

APP_SETTINGS: Dict[str, Any] = {
    "app_name": "Pinaka-GPT",
    "version": "1.0.0",
    "debug": True, # Set to False in production
}