import streamlit as st
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM,
    AutoModelForQuestionAnswering,
    pipeline
)
import sys
import os

# File processing libraries
try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None
    st.warning("⚠️ Install pypdf for PDF support: pip install pypdf")

try:
    from docx import Document
except ImportError:
    Document = None
    st.warning("⚠️ Install python-docx for DOCX support: pip install python-docx")

# Clear Streamlit cache if needed
if hasattr(st, 'cache_data'):
    st.cache_data.clear()
if hasattr(st, 'cache_resource'):
    st.cache_resource.clear()

# ---------------- CONFIG ----------------
st.set_page_config("Advanced Text AI", layout="wide")
st.title("🧠 Advanced Text Processing AI (Local Models)")
st.caption("Chat • Describe • Q&A • Summarize • Translate | CPU Optimized")

# ---------------- HELPER FUNCTIONS ----------------
def chunk_text(text, max_chars=800):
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

# ---------------- LOAD MODELS (LOCAL) ----------------
@st.cache_resource
def load_chat_model():
    """Load conversational model for chat and describe tasks"""
    try:
        tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
        model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base").to("cpu")
        return tokenizer, model
    except Exception as e:
        st.error(f"Failed to load chat model: {e}")
        return None, None

@st.cache_resource
def load_qa_model():
    """Load Q&A model"""
    try:
        qa_pipeline = pipeline(
            "question-answering",
            model="deepset/roberta-base-squad2",
            device=-1  # CPU
        )
        return qa_pipeline
    except Exception as e:
        st.error(f"Failed to load Q&A model: {e}")
        return None

@st.cache_resource
def load_summarizer():
    """Load summarization model"""
    try:
        summarizer_pipeline = pipeline(
            "summarization",
            model="facebook/bart-large-cnn",
            device=-1  # CPU
        )
        return summarizer_pipeline
    except Exception as e:
        st.error(f"Failed to load summarizer: {e}")
        return None

@st.cache_resource
def load_translator():
    """Load translation model"""
    try:
        translator_pipeline = pipeline(
            "translation",
            model="facebook/nllb-200-distilled-600M",
            device=-1  # CPU
        )
        return translator_pipeline
    except Exception as e:
        st.error(f"Failed to load translator: {e}")
        return None

# Load all models
chat_tokenizer, chat_model = load_chat_model()
qa_pipeline = load_qa_model()
summarizer_pipeline = load_summarizer()
translator_pipeline = load_translator()

# Language options for translation
language_map = {
    "Hindi": "hin_Deva",
    "Tamil": "tam_Taml",
    "Telugu": "tel_Telu",
    "Kannada": "kan_Knda",
    "Malayalam": "mal_Mlym",
    "French": "fra_Latn",
    "German": "deu_Latn",
    "Spanish": "spa_Latn"
}

# ---------------- UI ----------------
# File uploader
uploaded_file = st.file_uploader(
    "Upload a file (TXT, PDF, DOCX)",
    type=["txt", "pdf", "docx"]
)

file_text = ""

if uploaded_file:
    try:
        if uploaded_file.type == "text/plain":
            file_text = uploaded_file.read().decode("utf-8")
        elif uploaded_file.type == "application/pdf":
            if PdfReader is None:
                st.error("⚠️ PDF support requires: pip install pypdf")
            else:
                reader = PdfReader(uploaded_file)
                file_text = "\n".join([page.extract_text() for page in reader.pages])
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            if Document is None:
                st.error("⚠️ DOCX support requires: pip install python-docx")
            else:
                doc = Document(uploaded_file)
                file_text = "\n".join([para.text for para in doc.paragraphs])
        
        if file_text:
            st.success(f"✅ File loaded: {uploaded_file.name} ({len(file_text)} characters)")
    except Exception as e:
        st.error(f"Error reading file: {str(e)}")

text = st.text_area(
    "Enter text / document",
    value=file_text,
    height=250
)

task = st.selectbox(
    "Select Task",
    [
        "Chat Bot",
        "Describe Topic",
        "Document Q&A",
        "Summarize Large Text",
        "Translate Text"
    ]
)

if task == "Translate Text":
    target_lang = st.selectbox(
        "Select Target Language",
        list(language_map.keys())
    )

if task == "Document Q&A":
    question = st.text_input("Ask a question from the document")

# ---------------- RUN ----------------
if st.button("🚀 Run"):

    if not text.strip():
        st.warning("Please enter text")
        st.stop()

    with st.spinner("Processing..."):

        # 1️⃣ CHAT BOT
        if task == "Chat Bot":
            try:
                if chat_tokenizer is None or chat_model is None:
                    st.error("Chat model not loaded. Please check model installation.")
                    st.stop()
                
                prompt = f"User: {text}\nAssistant:"
                inputs = chat_tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512).to("cpu")
                
                outputs = chat_model.generate(
                    inputs.input_ids,
                    attention_mask=inputs.attention_mask,
                    max_length=300,
                    num_beams=3,
                    do_sample=True,
                    temperature=0.7,
                    repetition_penalty=1.5
                )
                
                response = chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
                # Extract just the assistant's response
                if "Assistant:" in response:
                    response = response.split("Assistant:")[-1].strip()
                
                st.subheader("Chat Response")
                st.write(response)
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Make sure the model is properly loaded and text is valid.")

        # 2️⃣ DESCRIBE TOPIC
        elif task == "Describe Topic":
            try:
                if chat_tokenizer is None or chat_model is None:
                    st.error("Chat model not loaded. Please check model installation.")
                    st.stop()
                
                prompt = f"Explain this topic: {text}"
                inputs = chat_tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512).to("cpu")
                
                outputs = chat_model.generate(
                    inputs.input_ids,
                    attention_mask=inputs.attention_mask,
                    max_length=400,
                    num_beams=4,
                    do_sample=True,
                    temperature=0.7
                )
                
                description = chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
                st.subheader("Description")
                st.write(description)
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Make sure the model is properly loaded and text is valid.")

        # 3️⃣ DOCUMENT Q&A
        elif task == "Document Q&A":
            if not question.strip():
                st.warning("Enter a question")
                st.stop()
            
            if qa_pipeline is None:
                st.error("Q&A model not loaded. Please check model installation.")
                st.stop()

            try:
                result = qa_pipeline(question=question, context=text)
                st.subheader("Answer")
                st.write(result["answer"])
                st.caption(f"Confidence: {result.get('score', 0):.2%}")
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Make sure the context is long enough and question is clear.")

        # 4️⃣ SUMMARIZATION
        elif task == "Summarize Large Text":
            try:
                if summarizer_pipeline is None:
                    st.error("Summarizer model not loaded. Please check model installation.")
                    st.stop()
                
                # Chunk text for large documents (BART has ~1024 token limit)
                chunks = chunk_text(text)
                
                if not chunks:
                    st.error("No valid text found to summarize.")
                    st.stop()
                
                summaries = []
                progress_bar = st.progress(0)
                
                # Summarize each chunk
                for i, chunk in enumerate(chunks):
                    try:
                        result = summarizer_pipeline(chunk, max_length=130, min_length=30, do_sample=False)
                        
                        # Handle pipeline output format
                        if isinstance(result, list) and len(result) > 0:
                            if isinstance(result[0], dict) and "summary_text" in result[0]:
                                summaries.append(result[0]["summary_text"])
                            elif isinstance(result[0], str):
                                summaries.append(result[0])
                        elif isinstance(result, dict) and "summary_text" in result:
                            summaries.append(result["summary_text"])
                    except Exception as e:
                        st.warning(f"Chunk {i+1} failed: {str(e)}")
                        continue
                    
                    progress_bar.progress((i + 1) / len(chunks))
                
                progress_bar.empty()
                
                if not summaries:
                    st.error("Summarization failed for all chunks. The text might be too large or invalid.")
                    st.stop()
                
                # Combine summaries
                final_summary = "\n\n".join(summaries)
                
                # Optional: Two-stage summary for very long documents
                if len(summaries) > 3:
                    try:
                        combined = " ".join(summaries)
                        if len(combined) > 2000:
                            combined = combined[:2000] + "..."
                        final_result = summarizer_pipeline(combined, max_length=200, min_length=50, do_sample=False)
                        if isinstance(final_result, list) and len(final_result) > 0:
                            if isinstance(final_result[0], dict) and "summary_text" in final_result[0]:
                                final_summary = final_result[0]["summary_text"]
                            elif isinstance(final_result[0], str):
                                final_summary = final_result[0]
                    except:
                        pass
                
                st.subheader("Summary")
                st.write(final_summary)
                
            except Exception as e:
                st.error(f"Summarization failed: {str(e)}")
                st.info("Large documents require chunked summarization (now enabled).")

        # 5️⃣ TRANSLATION
        elif task == "Translate Text":
            try:
                if translator_pipeline is None:
                    st.error("Translator model not loaded. Please check model installation.")
                    st.stop()
                
                chunks = chunk_text(text)

                if not chunks:
                    st.error("Nothing to translate.")
                    st.stop()

                translated_chunks = []
                progress = st.progress(0)

                # Map language names to language codes for NLLB
                lang_code_map = {
                    "Hindi": "hin_Deva",
                    "Tamil": "tam_Taml",
                    "Telugu": "tel_Telu",
                    "Kannada": "kan_Knda",
                    "Malayalam": "mal_Mlym",
                    "French": "fra_Latn",
                    "German": "deu_Latn",
                    "Spanish": "spa_Latn"
                }
                
                target_code = lang_code_map.get(target_lang, "fra_Latn")

                for i, chunk in enumerate(chunks):
                    try:
                        # Use NLLB pipeline for translation
                        result = translator_pipeline(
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
                            if chat_tokenizer and chat_model:
                                prompt = f"Translate this English text to {target_lang}: {chunk}"
                                inputs = chat_tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512).to("cpu")
                                outputs = chat_model.generate(
                                    inputs.input_ids,
                                    attention_mask=inputs.attention_mask,
                                    max_length=600,
                                    num_beams=3,
                                    temperature=0.3
                                )
                                fallback_translation = chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
                                translated_chunks.append(fallback_translation)
                            else:
                                translated_chunks.append(f"[Translation Failed: {chunk}]")

                    except Exception as e:
                        # Fallback to chat model if NLLB fails
                        try:
                            if chat_tokenizer and chat_model:
                                prompt = f"Translate to {target_lang}: {chunk}"
                                inputs = chat_tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512).to("cpu")
                                outputs = chat_model.generate(
                                    inputs.input_ids,
                                    attention_mask=inputs.attention_mask,
                                    max_length=600,
                                    num_beams=3,
                                    temperature=0.3
                                )
                                fallback_translation = chat_tokenizer.decode(outputs[0], skip_special_tokens=True)
                                translated_chunks.append(fallback_translation)
                            else:
                                translated_chunks.append(f"[Translation Failed: {chunk}]")
                        except:
                            translated_chunks.append(f"[Translation Failed: {chunk}]")

                    progress.progress((i + 1) / len(chunks))

                final_translation = "\n\n".join(translated_chunks)

                st.subheader("Translated Text")
                st.write(final_translation)

            except Exception as e:
                st.error(f"Translation failed unexpectedly: {str(e)}")
