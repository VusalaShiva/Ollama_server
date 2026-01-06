"""
Text Processor Service
Handles text processing using LOCAL transformers models only
Models: FLAN-T5, RoBERTa, BART, NLLB (via transformers library)
"""

import logging
from typing import Tuple, List, Dict, Any, Optional
import os
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM,
    pipeline
)

logger = logging.getLogger(__name__)


class TextProcessor:
    """
    Processes text using LOCAL transformers models only.
    All text processing tasks use local models for better performance and privacy.
    """
    
    def __init__(self):
        """Initialize with transformers models (lazy loading)"""
        self.chat_tokenizer = None
        self.chat_model = None
        self.qa_pipeline = None
        self.summarizer_pipeline = None
        self.translator_pipeline = None
        self._models_loaded = False
        
    def _load_models(self):
        """Load all models (lazy loading)"""
        if self._models_loaded:
            return
            
        try:
            logger.info("Loading text processing models...")
            
            # Chat/Describe model
            logger.info("Loading chat model (google/flan-t5-base)...")
            self.chat_tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
            self.chat_model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base").to("cpu")
            
            # Q&A model
            logger.info("Loading Q&A model (deepset/roberta-base-squad2)...")
            self.qa_pipeline = pipeline(
                "question-answering",
                model="deepset/roberta-base-squad2",
                device=-1  # CPU
            )
            
            # Summarization model
            logger.info("Loading summarizer (facebook/bart-large-cnn)...")
            self.summarizer_pipeline = pipeline(
                "summarization",
                model="facebook/bart-large-cnn",
                device=-1  # CPU
            )
            
            # Translation model
            logger.info("Loading translator (facebook/nllb-200-distilled-600M)...")
            self.translator_pipeline = pipeline(
                "translation",
                model="facebook/nllb-200-distilled-600M",
                device=-1  # CPU
            )
            
            self._models_loaded = True
            logger.info("✅ All text processing models loaded successfully")
            
        except Exception as e:
            logger.error(f"Failed to load text processing models: {e}")
            raise

    def _chunk_text(self, text: str, max_chars: int = 800) -> List[str]:
        """
        Helper function to chunk text
        Matches user's implementation exactly
        """
        chunks = []
        current = ""

        for line in text.splitlines():
            line = line.strip()

            if not line or len(line) < 3:
                continue

            # Remove URLs & emails
            if "http" in line or "www" in line or "@" in line:
                chunks.append(line)
                continue

            if len(current) + len(line) <= max_chars:
                current += line + " "
            else:
                chunks.append(current.strip())
                current = line + " "

        if current.strip():
            chunks.append(current.strip())

        return chunks

    async def chat(self, prompt: str) -> Tuple[str, str]:
        """Chat Bot Task - Uses FLAN-T5 (local)"""
        try:
            self._load_models()
            
            if self.chat_tokenizer is None or self.chat_model is None:
                raise ValueError("Chat model not loaded")
            
            prompt_text = f"User: {prompt}\nAssistant:"
            inputs = self.chat_tokenizer(prompt_text, return_tensors="pt", truncation=True, max_length=512).to("cpu")
            
            outputs = self.chat_model.generate(
                inputs.input_ids,
                attention_mask=inputs.attention_mask,
                max_length=300,
                num_beams=3,
                do_sample=True,
                temperature=0.7,
                repetition_penalty=1.5
            )
            
            response = self.chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Extract just the assistant's response
            if "Assistant:" in response:
                response = response.split("Assistant:")[-1].strip()
            
            return response, "google/flan-t5-base"
        except Exception as e:
            logger.error(f"Chat error: {e}")
            raise

    async def generate(self, prompt: str, sentence_count: int = 5) -> Tuple[str, str]:
        """Describe Topic (used for Story/Generate) - Uses FLAN-T5 (local)"""
        try:
            self._load_models()
            
            if self.chat_tokenizer is None or self.chat_model is None:
                raise ValueError("Chat model not loaded")
            
            prompt_text = f"Explain this topic: {prompt}"
            inputs = self.chat_tokenizer(prompt_text, return_tensors="pt", truncation=True, max_length=512).to("cpu")
            
            outputs = self.chat_model.generate(
                inputs.input_ids,
                attention_mask=inputs.attention_mask,
                max_length=400,
                num_beams=4,
                do_sample=True,
                temperature=0.7
            )
            
            description = self.chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
            return description, "google/flan-t5-base"
        except Exception as e:
            logger.error(f"Generate/Describe error: {e}")
            raise

    async def answer_question(self, question: str, context: str) -> Tuple[str, str]:
        """Document Q&A - Uses RoBERTa (local)"""
        try:
            self._load_models()
            
            if self.qa_pipeline is None:
                raise ValueError("Q&A model not loaded")
            
            result = self.qa_pipeline(question=question, context=context)
            return result["answer"], "deepset/roberta-base-squad2"
        except Exception as e:
            logger.error(f"QA error: {e}")
            raise

    async def summarize(self, text: str) -> Tuple[str, str]:
        """
        Summarize Large Text - Uses BART (local)
        Production-safe version with error handling and chunking support
        """
        try:
            self._load_models()
            
            if self.summarizer_pipeline is None:
                raise ValueError("Summarizer model not loaded")
            
            # Chunk text for large documents (BART has ~1024 token limit)
            chunks = self._chunk_text(text)
            
            if not chunks:
                raise ValueError("No valid text found to summarize.")
            
            logger.info(f"Summarizing {len(chunks)} chunks using BART (local)")
            summaries = []
            
            # Summarize each chunk
            for i, chunk in enumerate(chunks):
                try:
                    result = self.summarizer_pipeline(chunk, max_length=130, min_length=30, do_sample=False)
                    
                    # Handle pipeline output format
                    if isinstance(result, list) and len(result) > 0:
                        if isinstance(result[0], dict) and "summary_text" in result[0]:
                            summaries.append(result[0]["summary_text"])
                        elif isinstance(result[0], str):
                            summaries.append(result[0])
                    elif isinstance(result, dict) and "summary_text" in result:
                        summaries.append(result["summary_text"])
                except Exception as e:
                    logger.warning(f"Chunk {i+1}/{len(chunks)} failed: {e}")
                    continue
            
            if not summaries:
                raise ValueError("All chunks failed to summarize")
            
            # Combine summaries
            final_summary = "\n\n".join(summaries)
            
            # Optional: Two-stage summary for very long documents
            if len(summaries) > 3:
                try:
                    combined = " ".join(summaries)
                    if len(combined) > 2000:
                        combined = combined[:2000] + "..."
                    final_result = self.summarizer_pipeline(combined, max_length=200, min_length=50, do_sample=False)
                    if isinstance(final_result, list) and len(final_result) > 0:
                        if isinstance(final_result[0], dict) and "summary_text" in final_result[0]:
                            final_summary = final_result[0]["summary_text"]
                        elif isinstance(final_result[0], str):
                            final_summary = final_result[0]
                except Exception as compression_error:
                    logger.warning(f"Two-stage compression failed: {compression_error}")
            
            logger.info(f"Summarization completed: {len(summaries)} chunks → final summary ({len(final_summary)} chars)")
            return final_summary, "facebook/bart-large-cnn"

        except ValueError:
            # Re-raise ValueError as-is (already has user-friendly message)
            raise
        except Exception as e:
            logger.error(f"Summarization error: {type(e).__name__}: {e}", exc_info=True)
            raise

    async def translate(self, text: str, target_language: str = "es") -> Tuple[str, str]:
        """Translate Text - Uses NLLB (local)"""
        try:
            self._load_models()
            
            if self.translator_pipeline is None:
                raise ValueError("Translator model not loaded")
            
            chunks = self._chunk_text(text)
            if not chunks:
                return "Nothing to translate.", "facebook/nllb-200-distilled-600M"

            # Map language names to language codes for NLLB
            lang_code_map = {
                "Spanish": "spa_Latn",
                "French": "fra_Latn",
                "German": "deu_Latn",
                "Hindi": "hin_Deva",
                "Tamil": "tam_Taml",
                "Telugu": "tel_Telu",
                "Kannada": "kan_Knda",
                "Malayalam": "mal_Mlym",
                "Italian": "ita_Latn",
                "Portuguese": "por_Latn",
                "es": "spa_Latn",
                "fr": "fra_Latn",
                "de": "deu_Latn",
            }
            
            target_code = lang_code_map.get(target_language, "spa_Latn")
            translated_chunks = []
            
            for chunk in chunks:
                try:
                    # Use NLLB pipeline for translation
                    result = self.translator_pipeline(
                        chunk,
                        src_lang="eng_Latn",
                        tgt_lang=target_code
                    )
                    
                    # Handle pipeline output
                    if isinstance(result, list) and len(result) > 0:
                        translation = result[0].get("translation_text", "") if isinstance(result[0], dict) else result[0]
                    elif isinstance(result, dict):
                        translation = result.get("translation_text", "")
                    else:
                        translation = str(result)
                    
                    if translation and translation.strip() and translation != chunk:
                        translated_chunks.append(translation)
                    else:
                        # Fallback: Use chat model for translation
                        if self.chat_tokenizer and self.chat_model:
                            prompt_text = f"Translate this English text to {target_language}: {chunk}"
                            inputs = self.chat_tokenizer(prompt_text, return_tensors="pt", truncation=True, max_length=512).to("cpu")
                            outputs = self.chat_model.generate(
                                inputs.input_ids,
                                attention_mask=inputs.attention_mask,
                                max_length=600,
                                num_beams=3,
                                temperature=0.3
                            )
                            fallback_translation = self.chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
                            translated_chunks.append(fallback_translation)
                        else:
                            translated_chunks.append(f"[Translation Failed: {chunk}]")
                except Exception as e:
                    logger.error(f"Translation chunk error: {e}")
                    # Fallback to chat model if NLLB fails
                    try:
                        if self.chat_tokenizer and self.chat_model:
                            prompt_text = f"Translate to {target_language}: {chunk}"
                            inputs = self.chat_tokenizer(prompt_text, return_tensors="pt", truncation=True, max_length=512).to("cpu")
                            outputs = self.chat_model.generate(
                                inputs.input_ids,
                                attention_mask=inputs.attention_mask,
                                max_length=600,
                                num_beams=3,
                                temperature=0.3
                            )
                            fallback_translation = self.chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
                            translated_chunks.append(fallback_translation)
                        else:
                            translated_chunks.append(f"[Translation Failed: {chunk}]")
                    except:
                        translated_chunks.append(f"[Translation Failed: {chunk}]")
            
            if translated_chunks:
                return "\n\n".join(translated_chunks), "facebook/nllb-200-distilled-600M"
            else:
                raise ValueError("Translation failed for all chunks")

        except Exception as e:
            logger.error(f"Translation error: {e}")
            raise

    async def extract(self, text: str) -> Tuple[str, str]:
        """Extract information - Uses FLAN-T5 (local)"""
        try:
            self._load_models()
            
            if self.chat_tokenizer is None or self.chat_model is None:
                raise ValueError("Chat model not loaded")
            
            prompt_text = f"Extract key information from: {text}"
            inputs = self.chat_tokenizer(prompt_text, return_tensors="pt", truncation=True, max_length=512).to("cpu")
            
            outputs = self.chat_model.generate(
                inputs.input_ids,
                attention_mask=inputs.attention_mask,
                max_length=500,
                num_beams=3,
                temperature=0.3
            )
            
            extracted = self.chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
            return extracted, "google/flan-t5-base"
        except Exception as e:
            logger.error(f"Extraction error: {e}")
            raise

    async def analyze_sentiment(self, text: str) -> Tuple[str, str]:
        """Analyze Sentiment - Uses FLAN-T5 (local)"""
        try:
            self._load_models()
            
            if self.chat_tokenizer is None or self.chat_model is None:
                raise ValueError("Chat model not loaded")
            
            # Use chunks if text is long, but sentiment is usually whole-text
            chunks = self._chunk_text(text, max_chars=1000)
            chunk = chunks[0] if chunks else text[:1000]
            
            prompt_text = f"Analyze sentiment: {chunk}"
            inputs = self.chat_tokenizer(prompt_text, return_tensors="pt", truncation=True, max_length=512).to("cpu")
            
            outputs = self.chat_model.generate(
                inputs.input_ids,
                attention_mask=inputs.attention_mask,
                max_length=100,
                num_beams=3,
                temperature=0.3
            )
            
            sentiment = self.chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
            return sentiment, "google/flan-t5-base"
        except Exception as e:
            logger.error(f"Sentiment error: {e}")
            raise
