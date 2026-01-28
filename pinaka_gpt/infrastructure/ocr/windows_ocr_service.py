# pinaka-gpt/infrastructure/ocr/windows_ocr_service.py
"""
Service for interacting with the Windows OCR API.
"""
import asyncio
# To use the Windows OCR API, you need to install the following package:
# pip install winsdk
try:
    from winsdk.windows.graphics.imaging import BitmapDecoder
    from winsdk.windows.media.ocr import OcrEngine, OcrResultStatus
    from winsdk.windows.storage.streams import InMemoryRandomAccessStream
except ImportError:
    print("Warning: Windows SDK not installed. OCR functionality will be limited.")
    print("Install with: pip install winsdk")
    BitmapDecoder = None
    OcrEngine = None
    OcrResultStatus = None
    InMemoryRandomAccessStream = None


class WindowsOcrService:
    """
    Service for performing OCR using the Windows OCR API.
    """
    def __init__(self, language: str = "en-US"):
        if not OcrEngine:
            return
        # Try to create an OcrEngine for the specified language
        if OcrEngine.is_language_supported(language):
            self._ocr_engine = OcrEngine.try_create_from_language(language)
        else:
            # Fallback to the default language if the specified one is not available
            self._ocr_engine = OcrEngine.try_create_from_user_profile_languages()

    def perform_ocr(self, image_stream) -> str:
        """
        Performs OCR on the given image stream.
        """
        if not self._ocr_engine or not BitmapDecoder or not InMemoryRandomAccessStream:
            return "OCR is not available. Please install the Windows SDK."

        try:
            # The public POC code for this is a bit complex,
            # so this is a simplified version.
            # In a real implementation, we would need to handle async operations properly.
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            text = loop.run_until_complete(self._perform_ocr_async(image_stream))
            loop.close()
            return text
        except Exception as e:
            return f"An error occurred during OCR: {e}"

    async def _perform_ocr_async(self, image_stream) -> str:
        """
        Asynchronously performs OCR on the image stream.
        """
        # Create a stream that the Windows SDK can read.
        random_access_stream = InMemoryRandomAccessStream()
        await random_access_stream.write_async(image_stream.read())
        random_access_stream.seek(0)

        # Create a decoder to get the bitmap from the image stream.
        decoder = await BitmapDecoder.create_async(random_access_stream)
        bitmap = await decoder.get_software_bitmap_async()

        # Recognize text from the bitmap.
        ocr_result = await self._ocr_engine.recognize_async(bitmap)

        if ocr_result.status == OcrResultStatus.SUCCESS:
            return ocr_result.text
        else:
            return f"OCR failed with status: {ocr_result.status}"
