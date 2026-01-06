"""
LLM Service - Unified Interface
Routes requests to Ollama (local models only)
"""

import logging
from typing import Optional, Dict, Any
from .ollama_service import OllamaService

logger = logging.getLogger(__name__)


class LLMService:
    """
    Unified LLM service using Ollama (local GPU models only)
    All models run locally for privacy and performance.
    """
    
    # Model mappings
    MODEL_ALIASES = {
        # Primary models (Ollama)
        "qwen-7b": "qwen2.5:7b",
        "qwen2.5-7b": "qwen2.5:7b",
        "qwen": "qwen2.5:7b",
        
        "mistral-7b": "mistral:7b",
        "mistral": "mistral:7b",
        
        "llama-3-8b": "llama3:8b",
        "llama3": "llama3:8b",
        "llama": "llama3:8b",
        
        "codellama-7b": "codellama:7b",
        "codellama": "codellama:7b",
        "code": "codellama:7b",
        
        "deepseek-coder": "deepseek-coder:6.7b",
        "deepseek": "deepseek-coder:6.7b",
        
        # Fallback models
        "default": "qwen2.5:7b",
        "fallback": "mistral:7b"
    }
    
    def __init__(self):
        """Initialize LLM service with Ollama"""
        self.ollama = OllamaService()
        logger.info("🤖 LLM Service initialized")
    
    def resolve_model_name(self, model_name: Optional[str]) -> str:
        """
        Resolve model alias to actual Ollama model name
        
        Args:
            model_name: Model name or alias
            
        Returns:
            Actual Ollama model name
        """
        if not model_name:
            return self.MODEL_ALIASES["default"]
        
        model_name = model_name.lower().strip()
        
        # Check direct match first
        if model_name in self.ollama.get_available_models():
            return model_name
        
        # Check aliases
        if model_name in self.MODEL_ALIASES:
            resolved = self.MODEL_ALIASES[model_name]
            # Verify resolved model exists
            if resolved in self.ollama.get_available_models():
                return resolved
        
        # Default fallback
        logger.warning(f"⚠️ Model '{model_name}' not found, using default: qwen2.5:7b")
        return self.MODEL_ALIASES["default"]
    
    def route_model_by_task(self, task_type: str, prompt: str) -> str:
        """
        Automatically select model based on task type
        
        Args:
            task_type: Type of task (code, chat, reasoning, etc.)
            prompt: User's prompt (for context)
            
        Returns:
            Recommended model name
        """
        task_lower = task_type.lower()
        prompt_lower = prompt.lower()
        
        # Code-related tasks
        if "code" in task_lower or "program" in task_lower or "function" in task_lower:
            if "complex" in prompt_lower or "advanced" in prompt_lower:
                return "deepseek-coder:6.7b"
            return "codellama:7b"
        
        # Planning and reasoning
        if "plan" in task_lower or "reason" in task_lower or "analyze" in task_lower:
            return "llama3:8b"
        
        # Chat and general tasks
        if "chat" in task_lower or "conversation" in task_lower:
            return "qwen2.5:7b"
        
        # Workflow generation (from your app's context)
        if "workflow" in task_lower or "automate" in task_lower:
            return "qwen2.5:7b"
        
        # Default
        return "qwen2.5:7b"
    
    def chat(
        self,
        prompt: str,
        model: Optional[str] = None,
        task_type: Optional[str] = None,
        system: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Unified chat interface
        
        Args:
            prompt: User's message
            model: Specific model to use (optional)
            task_type: Type of task for auto-routing (optional)
            system: System prompt (optional)
            temperature: Sampling temperature
            max_tokens: Max tokens to generate
            
        Returns:
            Response dict with answer and metadata
        """
        # Auto-select model if not specified
        if not model and task_type:
            model = self.route_model_by_task(task_type, prompt)
        elif not model:
            model = self.MODEL_ALIASES["default"]
        
        # Resolve model name
        resolved_model = self.resolve_model_name(model)
        
        logger.info(f"💬 Chat request - Model: {resolved_model}, Task: {task_type or 'general'}")
        
        # Call Ollama
        result = self.ollama.chat(
            prompt=prompt,
            model=resolved_model,
            system=system,
            temperature=temperature,
            max_tokens=max_tokens
        )
        
        return result
    
    def get_available_models(self) -> Dict[str, Any]:
        """Get list of available models with details"""
        ollama_models = self.ollama.get_available_models()
        
        return {
            "ollama_models": ollama_models,
            "recommended_models": [
                "qwen2.5:7b",  # Best for general chat
                "mistral:7b",  # Fast fallback
                "llama3:8b",   # Best for reasoning
                "codellama:7b", # Best for code
                "deepseek-coder:6.7b"  # Best for complex code
            ],
            "model_aliases": self.MODEL_ALIASES,
            "status": "ready" if ollama_models else "no_models"
        }

