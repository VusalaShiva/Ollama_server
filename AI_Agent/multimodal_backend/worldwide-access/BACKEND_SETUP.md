# 🖥️ BACKEND Setup Guide - RTX 4090 Server

## 🎯 This Guide is for Backend (Server) Setup

**What you're setting up:** The AI server that runs on your RTX 4090 PC

**What this is NOT:** Frontend/React app setup (see `FRONTEND_SETUP.md`)

---

## 📍 Backend Location

```
AI_Agent/multimodal_backend/
```

This is where ALL backend code lives.

---

## 🚀 Quick Start (Backend Only)

### Step 1: Install Backend Dependencies

```powershell
cd AI_Agent\multimodal_backend

# Install base dependencies:
pip install -r requirements.txt

# Install missing dependencies (if needed):
pip install six

# Install GPU-enabled PyTorch (optional):
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
# Note: torchaudio is optional - skip if installation fails

# If InterpolationMode error occurs:
pip install --upgrade torchvision>=0.10.0

# Install Ollama Python client:
pip install ollama requests
```

**⚠️ Note:** If `torchaudio` installation fails, it's OK! It's optional and not required for Ollama.

### Step 2: Install Ollama (Backend)

```powershell
# Download from: https://ollama.ai/download
ollama pull qwen2.5:7b
ollama pull mistral:7b
ollama pull codellama:7b
```

### Step 3: Start Backend Server

```powershell
cd AI_Agent\multimodal_backend
python main.py

# Backend now running on: http://localhost:8501
```

### Step 4: Test Backend

```powershell
# Test health (use localhost, NOT 0.0.0.0):
curl http://localhost:8501/health

# Or open in browser:
# http://localhost:8501/health

# Test chat:
curl -X POST http://localhost:8501/chat ^
  -H "Content-Type: application/json" ^
  -H "X-API-Key: your-key" ^
  -d "{\"prompt\":\"Hello\",\"model\":\"qwen2.5:7b\"}"
```

**⚠️ Note:** Server shows `http://0.0.0.0:8501` but use `localhost` in browser/curl!

---

## 📁 Backend Files Structure

```
AI_Agent/multimodal_backend/
├── main.py                    ← MAIN BACKEND FILE (run this!)
├── requirements.txt           ← Backend Python dependencies
├── services/                  ← Backend services
│   ├── ollama_service.py     ← Ollama API integration
│   ├── llm_service.py        ← LLM model routing
│   └── security.py           ← API authentication
├── start_rtx4090_server.bat  ← Start backend script
└── test_rtx4090_server.py    ← Test backend endpoints
```

---

## 🌐 Making Backend Accessible

### For Local Testing:
- Backend runs on: `http://localhost:8501`
- Only accessible from your PC

### For Worldwide Access:
Follow these guides (in order):
1. `02-SERVER_SETUP.md` - Basic backend setup
2. `03-CHOOSE_METHOD.md` - Choose access method
3. `04A-NGROK_SETUP.md` - OR `04B-PORT_FORWARDING_SETUP.md` - OR `04C-DYNAMIC_DNS_SETUP.md`
4. `05-SECURITY_SETUP.md` - Secure your backend

**Result:** Backend accessible at `http://YOUR_PUBLIC_URL:8501`

---

## 🔒 Backend Security

### API Keys (Backend Side):

**In `main.py`:**
```python
# Enable security decorators
@require_api_key
@rate_limit(max_requests=10, window_seconds=60)
```

**In `services/security.py`:**
```python
# Set your API keys
self.valid_api_keys = ["key1", "key2", "key3"]
```

**Environment Variable:**
```powershell
$env:API_KEYS="key1,key2,key3"
```

---

## 📊 Backend Endpoints

Your backend provides these endpoints:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Check backend status |
| `/chat` | POST | AI chat endpoint |
| `/models` | GET | List available models |
| `/` | GET | Backend info |

---

## 🎯 Backend Deployment Checklist

Before users can use your app, backend must be:

- [ ] Installed (`pip install -r requirements.txt`)
- [ ] Ollama installed and models downloaded
- [ ] Running (`python main.py`)
- [ ] Accessible from internet (port forwarding/ngrok/etc.)
- [ ] Secured (API keys enabled)
- [ ] Tested (can reach from external network)

---

## 🆘 Backend Troubleshooting

### "Backend won't start"
```powershell
# Check Python version:
python --version  # Need 3.8+

# Check dependencies:
pip install -r requirements.txt

# Check port is free:
netstat -ano | findstr :8501
```

### "Ollama not found"
```powershell
# Install Ollama:
# https://ollama.ai/download

# Verify:
ollama --version
```

### "Models not available"
```powershell
# Download models:
ollama pull qwen2.5:7b

# Verify:
ollama list
```

---

## ✅ Backend is Ready When:

- ✅ `python main.py` starts without errors
- ✅ `http://localhost:8501/health` returns status
- ✅ `/chat` endpoint responds (with API key)
- ✅ Can access from external network
- ✅ GPU is being used (`nvidia-smi` shows activity)

---

## 📚 Next Steps

1. **Backend setup complete?** → See `FRONTEND_SETUP.md` to connect your app
2. **Backend not accessible?** → See `04B-PORT_FORWARDING_SETUP.md`
3. **Backend security issues?** → See `05-SECURITY_SETUP.md`

---

## 🎯 Key Point

**This is BACKEND setup only!**

- ✅ Run on RTX 4090 PC
- ✅ Provides API endpoints
- ✅ Processes AI requests
- ❌ NOT your React app
- ❌ NOT user-facing code

**For frontend (app) setup, see:** `FRONTEND_SETUP.md`

---

**Backend setup complete! 🎉**

