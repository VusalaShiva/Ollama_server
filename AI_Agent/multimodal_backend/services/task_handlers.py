"""
Task Handlers
Handles specific AI tasks using appropriate models
"""

import logging
import base64
import io
import json
from typing import Tuple, Optional
import aiohttp

logger = logging.getLogger(__name__)


class TaskHandlers:
    """Handles all AI task processing - Ollama only"""
    
    def __init__(self, model_router):
        self.model_router = model_router
        logger.info("TaskHandlers initialized - Ollama only (HuggingFace removed)")
    
    async def handle_summarize(self, text: str) -> Tuple[str, str]:
        """Summarize text using BART"""
        model, model_name = await self.model_router.load_model("summarize")
        
        result = await self._call_huggingface_api(
            model_name,
            text,
            {"max_length": 142, "min_length": 56, "do_sample": False}
        )
        
        return result, model_name
    
    async def handle_translate(self, text: str, target_language: str = "es") -> Tuple[str, str]:
        """Translate text using Helsinki-NLP models"""
        # Map language codes to model names
        language_models = {
            "es": "Helsinki-NLP/opus-mt-en-es",
            "fr": "Helsinki-NLP/opus-mt-en-fr",
            "de": "Helsinki-NLP/opus-mt-en-de",
            "it": "Helsinki-NLP/opus-mt-en-it",
            "pt": "Helsinki-NLP/opus-mt-en-pt",
            "ru": "Helsinki-NLP/opus-mt-en-ru",
            "zh": "Helsinki-NLP/opus-mt-en-zh",
            "ja": "Helsinki-NLP/opus-mt-en-jap",
        }
        
        model_name = language_models.get(target_language, "Helsinki-NLP/opus-mt-en-es")
        
        result = await self._call_huggingface_api(
            model_name,
            text
        )
        
        return result, model_name
    
    async def handle_extract(self, text: str) -> Tuple[str, str]:
        """Extract key information from text using FLAN-T5"""
        model, model_name = await self.model_router.load_model("generate")
        
        prompt = f"Extract the key information, entities, and main points from the following text:\n\n{text}"
        
        result = await self._call_huggingface_api(
            model_name,
            prompt,
            {"max_length": 200, "temperature": 0.3}
        )
        
        return result, model_name
    
    async def handle_sentiment(self, text: str) -> Tuple[str, str]:
        """Analyze sentiment using DistilBERT"""
        model, model_name = await self.model_router.load_model("sentiment")
        
        result = await self._call_huggingface_api(
            model_name,
            text
        )
        
        # Parse result (usually returns label and score)
        try:
            if isinstance(result, str):
                result = json.loads(result)
            if isinstance(result, list) and len(result) > 0:
                result = result[0]
            
            label = result.get("label", "UNKNOWN")
            score = result.get("score", 0)
            
            return f"Sentiment: {label} (confidence: {score:.2%})", model_name
        except:
            return f"Sentiment analysis: {result}", model_name
    
    async def handle_generate(self, prompt: str) -> Tuple[str, str]:
        """Generate text using FLAN-T5"""
        model, model_name = await self.model_router.load_model("generate")
        
        result = await self._call_huggingface_api(
            model_name,
            prompt,
            {"max_length": 200, "temperature": 0.7}
        )
        
        return result, model_name
    
    async def handle_qa(self, question: str, context: str) -> Tuple[str, str]:
        """Answer question using RoBERTa SQuAD"""
        model, model_name = await self.model_router.load_model("qa")
        
        # Format for QA model
        inputs = {
            "question": question,
            "context": context
        }
        
        result = await self._call_huggingface_api(
            model_name,
            inputs
        )
        
        # Parse answer
        try:
            if isinstance(result, str):
                result = json.loads(result)
            answer = result.get("answer", result)
            return str(answer), model_name
        except:
            return str(result), model_name
    
    async def handle_image_caption(self, image_base64: str) -> Tuple[str, str]:
        """Generate image caption using BLIP"""
        model, model_name = await self.model_router.load_model("image_caption")
        
        # Clean base64 string
        if "," in image_base64:
            image_base64 = image_base64.split(",")[1]
        
        result = await self._call_huggingface_api(
            model_name,
            image_base64,
            {"max_length": 50, "num_beams": 5}
        )
        
        return result, model_name
    
    async def handle_image_ocr(self, image_base64: str) -> Tuple[str, str]:
        """Extract text from image using Tesseract"""
        model_config, _ = await self.model_router.load_model("image_ocr")
        
        # Decode base64 image
        if "," in image_base64:
            image_base64 = image_base64.split(",")[1]
        
        image_data = base64.b64decode(image_base64)
        image = model_config["Image"].open(io.BytesIO(image_data))
        
        # Extract text
        text = model_config["pytesseract"].image_to_string(image)
        
        return text.strip(), "tesseract"

