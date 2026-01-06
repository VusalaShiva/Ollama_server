"""
Ollama Service
Handles LLM models via Ollama (local GPU-accelerated)
Supports: Qwen, Mistral, Llama, CodeLlama, DeepSeek
"""

import logging
import subprocess
import json
import time
from typing import Optional, Dict, Any, List
import requests

logger = logging.getLogger(__name__)


class OllamaService:
    """
    Service for running LLMs via Ollama
    All models run locally on GPU (RTX 4090)
    """
    
    def __init__(self, base_url: str = "http://localhost:11434"):
        """
        Initialize Ollama service
        
        Args:
            base_url: Ollama API endpoint (default: localhost)
        """
        self.base_url = base_url
        self.available_models = []
        self._check_ollama_available()
        self._load_available_models()
    
    def _check_ollama_available(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                logger.info("✅ Ollama is running and accessible")
                return True
            else:
                logger.warning(f"⚠️ Ollama returned status {response.status_code}")
                return False
        except Exception as e:
            logger.error(f"❌ Ollama not available: {str(e)}")
            logger.error("💡 Make sure Ollama is installed and running:")
            logger.error("   Windows: Download from https://ollama.ai/download")
            logger.error("   Or run: winget install Ollama.Ollama")
            return False
    
    def _load_available_models(self):
        """Load list of available Ollama models"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                self.available_models = [model['name'] for model in data.get('models', [])]
                logger.info(f"📦 Available Ollama models: {', '.join(self.available_models)}")
            else:
                self.available_models = []
        except Exception as e:
            logger.warning(f"Could not load model list: {str(e)}")
            self.available_models = []
    
    def get_available_models(self) -> List[str]:
        """Get list of available models"""
        return self.available_models
    
    def chat(
        self,
        prompt: str,
        model: str = "qwen2.5:7b",
        system: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        stream: bool = False
    ) -> Dict[str, Any]:
        """
        Chat with LLM model via Ollama
        
        Args:
            prompt: User's message/prompt
            model: Model name (e.g., "qwen2.5:7b", "mistral:7b", "codellama:7b")
            system: System prompt (optional)
            temperature: Sampling temperature (0.0-1.0)
            max_tokens: Maximum tokens to generate
            stream: Whether to stream response
            
        Returns:
            Dict with response, model, and metadata
        """
        start_time = time.time()
        
        try:
            # Prepare request payload
            payload = {
                "model": model,
                "prompt": prompt,
                "stream": stream,
                "options": {
                    "temperature": temperature
                }
            }
            
            if system:
                payload["system"] = system
            
            if max_tokens:
                payload["options"]["num_predict"] = max_tokens
            
            # Call Ollama API
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=300  # 5 minute timeout for long responses
            )
            
            if response.status_code != 200:
                error_msg = f"Ollama API error: {response.status_code}"
                try:
                    error_data = response.json()
                    error_msg = error_data.get('error', error_msg)
                except:
                    error_msg = response.text
                
                logger.error(error_msg)
                
                # Try fallback model
                if model != "mistral:7b":
                    logger.info(f"🔄 Trying fallback model: mistral:7b")
                    return self.chat(prompt, model="mistral:7b", system=system, temperature=temperature)
                
                return {
                    "response": f"Error: {error_msg}",
                    "model": model,
                    "status": "error",
                    "processing_time": time.time() - start_time
                }
            
            result = response.json()
            
            processing_time = time.time() - start_time
            
            return {
                "response": result.get("response", ""),
                "model": model,
                "status": "success",
                "processing_time": round(processing_time, 2),
                "total_duration": result.get("total_duration", 0),
                "load_duration": result.get("load_duration", 0),
                "prompt_eval_count": result.get("prompt_eval_count", 0),
                "eval_count": result.get("eval_count", 0)
            }
            
        except requests.exceptions.Timeout:
            return {
                "response": "Request timeout. The model may be processing a long response. Please try again.",
                "model": model,
                "status": "timeout",
                "processing_time": time.time() - start_time
            }
        except Exception as e:
            logger.error(f"Error in Ollama chat: {str(e)}", exc_info=True)
            return {
                "response": f"Error: {str(e)}",
                "model": model,
                "status": "error",
                "processing_time": time.time() - start_time
            }
    
    def list_models(self) -> Dict[str, Any]:
        """Get detailed list of available models"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                return response.json()
            else:
                return {"models": []}
        except Exception as e:
            logger.error(f"Error listing models: {str(e)}")
            return {"models": []}
    
    def pull_model(self, model_name: str) -> Dict[str, Any]:
        """
        Pull/download a model (this takes time - 5-30 minutes)
        
        Args:
            model_name: Model to download (e.g., "qwen2.5:7b")
        """
        try:
            logger.info(f"📥 Pulling model: {model_name} (this may take 10-30 minutes)...")
            
            # Use subprocess for pull (it streams progress)
            process = subprocess.Popen(
                ["ollama", "pull", model_name],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            # Wait for completion
            stdout, stderr = process.communicate()
            
            if process.returncode == 0:
                logger.info(f"✅ Model {model_name} pulled successfully")
                self._load_available_models()  # Refresh model list
                return {
                    "status": "success",
                    "model": model_name,
                    "message": f"Model {model_name} downloaded successfully"
                }
            else:
                error_msg = stderr or stdout
                logger.error(f"❌ Failed to pull model: {error_msg}")
                return {
                    "status": "error",
                    "model": model_name,
                    "error": error_msg
                }
                
        except FileNotFoundError:
            logger.error("❌ Ollama CLI not found. Make sure Ollama is installed.")
            return {
                "status": "error",
                "model": model_name,
                "error": "Ollama CLI not found. Install from https://ollama.ai/download"
            }
        except Exception as e:
            logger.error(f"Error pulling model: {str(e)}")
            return {
                "status": "error",
                "model": model_name,
                "error": str(e)
            }

