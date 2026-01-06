# CtrlChecks Multimodal AI Backend

> **🖥️ BACKEND (Server)** - Runs on your RTX 4090 PC or server

FastAPI backend for all AI/ML processing using **LOCAL models** (BLIP, FLAN-T5, Ollama).

**For Frontend (React App) setup, see:** `worldwide-access/FRONTEND_SETUP.md`

## 🎯 Architecture

```
React Frontend
    ↓
Supabase Edge Function (validation/proxy only)
    ↓
Python FastAPI Backend (THIS) ← All AI processing here
    ↓
Local Models (BLIP, FLAN-T5 on CPU)
```

## ✅ Models Used (Local)

- **BLIP**: `Salesforce/blip-image-captioning-base` - Image captioning (CPU)
- **FLAN-T5**: `google/flan-t5-base` - Text generation/expansion (CPU)
- **Ollama Models** (GPU-accelerated, LOCAL): 
  - `qwen2.5:7b` - Primary model for chat, summarization, translation, etc.
  - `mistral:7b` - Fast fallback model
  - `llama3:8b` - Best for reasoning tasks
  - `codellama:7b` - Best for code generation
  - `deepseek-coder:6.7b` - Best for complex code tasks

**Note:** The application uses **local Ollama models only** for all text processing tasks. No external API dependencies required.

## 📦 Setup

### 1. Install Dependencies

```bash
cd AI_Agent/multimodal_backend
pip install -r requirements.txt
```

### 1.5. Install and Setup Ollama (Recommended for Local Development)

**For Windows:**
```bash
# Download from https://ollama.ai/download
# Or use winget:
winget install Ollama.Ollama
```

**After installing Ollama, download models:**
```bash
ollama pull qwen2.5:7b
ollama pull mistral:7b
```

**Note:** 
- First run will download CPU models (~1-2GB). This only happens once.
- Ollama models are downloaded separately and run on GPU if available.
- The app requires Ollama to be installed and models to be downloaded. No external APIs needed.

### 2. Run the Server

```bash
python main.py
```

Server runs on: `http://localhost:8501`

### 3. Configure Supabase

In Supabase Dashboard → Edge Functions → Secrets:
- Add: `PYTHON_BACKEND_URL=http://localhost:8501` (for local dev)
- For production: Use your deployed Python backend URL

## 🚀 API Endpoints

### POST `/process`

**Request:**
```json
{
  "task": "image_caption" | "story" | "image_prompt" | "summarize" | "translate" | "extract" | "sentiment" | "generate" | "qa",
  "image": "data:image/jpeg;base64,...",  // For image tasks
  "input": "Text to process...",  // For text tasks
  "sentence_count": 5,  // For story mode (2-10)
  "target_language": "es",  // For translation
  "question": "What is...?",  // For QA
  "context": "..."  // For QA
}
```

**Response:**
```json
{
  "success": true,
  "output": "Result text...",
  "model_used": "Salesforce/blip-image-captioning-base",
  "processing_time": 2.34
}
```

## 🎯 Image Tasks

- **`image_caption`**: Short note (one sentence) - Uses BLIP
- **`story`**: Detailed story (multi-sentence) - Uses BLIP + FLAN-T5
- **`image_prompt`**: Stable Diffusion prompt - Uses BLIP + enhancement

## 📝 Text Tasks

- **`summarize`**: Text summarization - Uses Ollama (qwen2.5:7b) or FLAN-T5 (fallback)
- **`translate`**: Text translation - Uses Ollama (qwen2.5:7b) or NLLB (fallback)
- **`extract`**: Information extraction - Uses Ollama (qwen2.5:7b) or Mistral (fallback)
- **`sentiment`**: Sentiment analysis - Uses Ollama (qwen2.5:7b) or Mistral (fallback)
- **`generate`**: Text generation - Uses Ollama (qwen2.5:7b) or Mistral (fallback)
- **`qa`**: Question answering - Uses Ollama (qwen2.5:7b) or RoBERTa (fallback)
- **`chat`**: Chat/Conversation - Uses Ollama (qwen2.5:7b) or Mistral (fallback)

## ⚙️ Configuration

### Environment Variables

```bash
# Optional: Set port
export PORT=8501

# Optional: Set log level
export LOG_LEVEL=INFO
```

### Model Requirements

The application uses **Ollama (Local) only** for all text tasks:
- ✅ Faster (runs on local GPU if available)
- ✅ Private (no data sent to external APIs)
- ✅ Free (no API costs)
- ✅ Requires: Ollama installed and models downloaded

**No external API keys or dependencies needed!**

## 🐛 Troubleshooting

### Issue: "Model not found"

**Solution:** Models download automatically on first run. Wait for download to complete.

### Issue: "Out of memory"

**Solution:** Models run on CPU. If you have limited RAM, close other applications.

### Issue: "Connection refused"

**Solution:** 
1. Make sure Python backend is running: `python main.py`
2. Check `PYTHON_BACKEND_URL` in Supabase secrets

### Issue: "Module not found"

**Solution:**
```bash
pip install -r requirements.txt
```

## 📊 Performance

- **First request**: 10-30 seconds (model loading)
- **Subsequent requests**: 2-10 seconds (models cached)
- **Memory usage**: ~2-3GB RAM
- **CPU**: Uses all available cores

## 🎉 Why This Works

1. ✅ **BLIP runs locally** - No API limitations
2. ✅ **FLAN-T5 runs locally** - No API limitations
3. ✅ **Matches Streamlit code** - Same models, same parameters
4. ✅ **No 500 errors** - Proper error handling
5. ✅ **Production ready** - Scalable architecture

## 🖥️ BACKEND Setup Guides

### RTX 4090 GPU Setup (Backend Server):

**Quick Start:**
- `worldwide-access/BACKEND_SETUP.md` - ⭐ Backend quick start guide
- `worldwide-access/README.md` - Complete backend setup guide

**Step-by-Step:**
- Setup server: `worldwide-access/02-SERVER_SETUP.md`
- Make accessible: `worldwide-access/03-CHOOSE_METHOD.md`
- Security: `worldwide-access/05-SECURITY_SETUP.md`

### Understanding Structure:
- `DEPLOYMENT_STRUCTURE.md` - Backend vs Frontend explained

## 📱 FRONTEND Setup Guides

### React App Integration:

**Quick Start:**
- `worldwide-access/FRONTEND_SETUP.md` - ⭐ Frontend quick start guide

**Detailed:**
- `worldwide-access/06-REACT_INTEGRATION.md` - Complete frontend guide

## 📚 Next Steps

1. Deploy Python backend to production (Heroku, Railway, etc.)
2. Update `PYTHON_BACKEND_URL` in Supabase secrets
3. Test all image processing modes
4. Monitor performance and optimize if needed
5. For GPU setup: See `worldwide-access/` folder
