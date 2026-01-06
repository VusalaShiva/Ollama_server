"""
Model Router Service
Manages model loading and routing to appropriate models based on task
"""

import logging
from typing import Dict, Optional, Tuple
import os

logger = logging.getLogger(__name__)


class ModelRouter:
    """
    Routes tasks to appropriate free models
    
    Models are loaded lazily (only when needed)
    """
    
    def __init__(self):
        self.loaded_models: Dict[str, any] = {}
        # NOTE: HuggingFace provider removed - only local models (Ollama) supported
        # These configs are kept for compatibility but will route to Ollama
        self.model_configs = {
            "summarize": {
                "model_name": "qwen2.5:7b",  # Using Ollama model
                "provider": "ollama",
                "type": "summarization"
            },
            "translate": {
                "model_name": "qwen2.5:7b",  # Using Ollama model
                "provider": "ollama",
                "type": "translation"
            },
            "sentiment": {
                "model_name": "qwen2.5:7b",  # Using Ollama model
                "provider": "ollama",
                "type": "sentiment"
            },
            "qa": {
                "model_name": "qwen2.5:7b",  # Using Ollama model
                "provider": "ollama",
                "type": "qa"
            },
            "generate": {
                "model_name": "qwen2.5:7b",  # Using Ollama model
                "provider": "ollama",
                "type": "text-generation"
            },
            "image_caption": {
                "model_name": "qwen2.5:7b",  # Using Ollama model (image captioning via Ollama vision)
                "provider": "ollama",
                "type": "image-to-text"
            },
            "image_ocr": {
                "model_name": "tesseract",
                "provider": "local",
                "type": "ocr"
            }
        }
        logger.info("ModelRouter initialized - Ollama only (HuggingFace removed)")
    
    def get_loaded_models(self) -> list:
        """Get list of currently loaded models"""
        return list(self.loaded_models.keys())
    
    def get_model_config(self, task: str) -> Optional[Dict]:
        """Get model configuration for a task"""
        return self.model_configs.get(task)
    
    async def load_model(self, task: str) -> Tuple[any, str]:
        """
        Load model for a task (lazy loading)
        
        Returns: (model, model_name)
        """
        config = self.get_model_config(task)
        if not config:
            raise ValueError(f"No model configuration for task: {task}")
        
        model_name = config["model_name"]
        
        # Check if already loaded
        if model_name in self.loaded_models:
            logger.info(f"Using cached model: {model_name}")
            return self.loaded_models[model_name], model_name
        
        # Load model based on provider
        logger.info(f"Loading model: {model_name} for task: {task}")
        
        if config["provider"] == "ollama":
            model = await self._load_ollama_model(model_name, config["type"])
        elif config["provider"] == "local":
            model = await self._load_local_model(model_name, config["type"])
        else:
            raise ValueError(f"Unknown provider: {config['provider']}. Only 'ollama' and 'local' are supported.")
        
        # Cache model
        self.loaded_models[model_name] = model
        
        return model, model_name
    
    async def _load_ollama_model(self, model_name: str, model_type: str):
        """Load Ollama model configuration"""
        # Ollama models are accessed via the OllamaService
        # This just returns the configuration
        return {
            "model_name": model_name,
            "provider": "ollama",
            "type": model_type,
        }
    
    async def _load_local_model(self, model_name: str, model_type: str):
        """Load local model (e.g., Tesseract for OCR)"""
        if model_name == "tesseract":
            try:
                import pytesseract
                from PIL import Image
                return {
                    "model_name": "tesseract",
                    "provider": "local",
                    "type": "ocr",
                    "pytesseract": pytesseract,
                    "Image": Image
                }
            except ImportError:
                raise ImportError("pytesseract and Pillow required for OCR. Install: pip install pytesseract pillow")
        
        raise ValueError(f"Unknown local model: {model_name}")

