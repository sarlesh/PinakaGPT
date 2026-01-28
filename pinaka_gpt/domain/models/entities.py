# pinaka-gpt/domain/models/entities.py
"""
Domain entities for the Pinaka-GPT application.

This file defines the core data structures (entities) that represent the
fundamental concepts in our application's domain. These entities are
plain data classes with no business logic, ensuring a clean separation
of concerns. They are used across all layers of the application to
pass data between components.
"""

from dataclasses import dataclass
from typing import List, Optional

@dataclass
class TextPayload:
    """
    Represents a simple text input from the user.
    """
    content: str

@dataclass
class FilePayload:
    """
    Represents a file input from the user.
    """
    file_path: str
    content: Optional[bytes] = None

@dataclass
class ImagePayload:
    """
    Represents an image file input for OCR processing.
    """
    file_path: str
    content: Optional[bytes] = None

@dataclass
class TranslationPayload:
    """
    Represents a text input for translation, including the target language.
    """
    content: str
    target_language: str

@dataclass
class RAGPayload:
    """
    Represents a query for the RAG feature, including a list of file paths.
    """
    query: str
    file_paths: List[str]

@dataclass
class LLMResult:
    """
    Represents the output from a Large Language Model.
    """
    text: str

@dataclass
class OCRResult:
    """
    Represents the text extracted from an image by the OCR service.
    """
    text: str

@dataclass
class SummarizationResult:
    """
    Represents a summarized text.
    """
    summary: str

@dataclass
class TranslationResult:
    """
    Represents a translated text.
    """
    translated_text: str

@dataclass
class CodeExplanationResult:
    """
    Represents an explanation of a code snippet.
    """
    explanation: str