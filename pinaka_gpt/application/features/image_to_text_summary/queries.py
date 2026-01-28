# pinaka-gpt/application/features/image_to_text_summary/queries.py
"""
Queries for the Image to Text Summary feature.
"""
from pinaka_gpt.infrastructure.ocr.windows_ocr_service import WindowsOcrService
from pinaka_gpt.infrastructure.ai.llm_service import LLMService

class OcrSummarizeQuery:
    """
    Query to perform OCR on an image and summarize the text.
    """
    def __init__(self):
        self.ocr_service = WindowsOcrService()
        self.llm_service = LLMService("image_to_text_summary")

    def execute(self, image_stream) -> dict:
        """
        Executes the query.
        """
        # 1. Perform OCR
        text = self.ocr_service.perform_ocr(image_stream)

        # 2. Summarize the extracted text
        summary = self.llm_service.get_summary(text)

        return {"text": text, "summary": summary}
