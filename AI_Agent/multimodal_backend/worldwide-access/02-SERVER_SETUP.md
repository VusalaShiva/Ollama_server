# 🖥️ Step 2: Basic Server Setup

## ⚡ Goal: Get Your Server Running Locally First

Before making it accessible worldwide, let's make sure it works locally!

**Time:** ~30 minutes

---

## ✅ Prerequisites Checklist

Before starting, ensure you have:
- [ ] RTX 4090 PC
- [ ] Windows or Linux OS
- [ ] Python 3.8+ installed
- [ ] Internet connection
- [ ] Administrator access

---

## 📦 Step 2.1: Install Ollama (5 minutes)

Ollama is what runs your AI models locally.

### Windows:
```powershell
# Option 1: Download installer
# Visit: https://ollama.ai/download
# Download and run installer

# Option 2: Use winget
winget install Ollama.Ollama

# Verify installation:
ollama --version
```

### Linux/Ubuntu:
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Verify:
```powershell
# Check Ollama is running:
ollama list
# Should show empty list (no models yet, that's OK!)
```

**✅ Checkpoint:** If `ollama --version` works, you're good!

---

## 🤖 Step 2.2: Download AI Models (20-30 minutes)

Download the models your server will use.

```powershell
# Open PowerShell/Terminal and run these commands:

# Essential models (start with these):
ollama pull qwen2.5:7b      # Best for general chat (4GB)
ollama pull mistral:7b       # Fast fallback (4GB)
ollama pull codellama:7b     # Best for code (4GB)

# Optional models (download later if needed):
ollama pull llama3:8b        # Best for reasoning (5GB)
ollama pull deepseek-coder:6.7b  # Advanced code (4GB)
```

**Note:** 
- Each model is 4-8GB
- Downloads happen automatically
- Total time: 20-30 minutes
- Can run commands in parallel (multiple terminals)

### Verify Models Downloaded:
```powershell
ollama list
# Should show your downloaded models
```

**✅ Checkpoint:** `ollama list` shows at least 3 models!

---

## 🐍 Step 2.3: Install Python Dependencies (5 minutes)

```powershell
# Navigate to backend folder:
cd AI_Agent\multimodal_backend

# Install base dependencies:
pip install -r requirements.txt

# Install missing dependencies (if needed):
pip install six

# Install GPU-enabled PyTorch (optional but recommended):
# Note: torchaudio is optional - skip if it fails
# Install compatible versions together:
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

# If InterpolationMode error occurs, upgrade torchvision:
pip install --upgrade torchvision>=0.10.0

# If torchaudio is needed (optional):
# pip install torchaudio --index-url https://download.pytorch.org/whl/cu121
# OR try without CUDA version:
# pip install torchaudio

# Install Ollama Python client:
pip install ollama requests
```

**⚠️ Note:** If `torchaudio` installation fails, it's OK! It's optional and not required for Ollama models.

**✅ Checkpoint:** No errors during installation! (torchaudio error is OK to ignore)

---

## 🚀 Step 2.4: Start the Server (1 minute)

```powershell
# Make sure you're in the backend folder:
cd AI_Agent\multimodal_backend

# Start server:
python main.py

# You should see:
# INFO:     Uvicorn running on http://0.0.0.0:8501
```

**Keep this terminal open!** The server needs to keep running.

**✅ Checkpoint:** Server starts without errors!

---

## 🧪 Step 2.5: Test Locally (2 minutes)

### ⚠️ Important: Use `localhost` NOT `0.0.0.0`

The server shows `http://0.0.0.0:8501` but **use `localhost` in your browser!**

### Test 1: Health Check
Open browser and visit:
```
http://localhost:8501/health
```

**NOT:** `http://0.0.0.0:8501/health` ❌ (won't work in browser)

Should show:
```json
{
  "status": "healthy",
  "gpu": { "available": true },
  "ollama": { "available": true, "models": [...] }
}
```

### Test 2: Root Endpoint
Visit:
```
http://localhost:8501/
```

**NOT:** `http://0.0.0.0:8501/` ❌

Should show server info.

### Test 3: List Models
Visit:
```
http://localhost:8501/models
```

**NOT:** `http://0.0.0.0:8501/models` ❌

Should list your downloaded models.

### Test 4: Chat Endpoint (Optional)
```powershell
# In another terminal:
python test_rtx4090_server.py
```

Or test manually:
```powershell
curl -X POST http://localhost:8501/chat -H "Content-Type: application/json" -d "{\"prompt\":\"Hello!\",\"model\":\"qwen2.5:7b\"}"
```

**✅ Checkpoint:** All tests pass!

---

## 🎯 Success Checklist

Before moving to next step, verify:
- [ ] Ollama installed and running
- [ ] At least 3 models downloaded (`ollama list` shows them)
- [ ] Python dependencies installed
- [ ] Server starts without errors (`python main.py`)
- [ ] `http://localhost:8501/health` works
- [ ] `/models` endpoint shows your models
- [ ] Server responds to requests

---

## 🆘 Troubleshooting

### "Ollama not found"
- ✅ Make sure Ollama is installed
- ✅ Restart terminal after installation
- ✅ Check: `ollama --version`

### "No models available"
- ✅ Run: `ollama pull qwen2.5:7b`
- ✅ Check: `ollama list`
- ✅ Wait for downloads to complete

### "Port 8501 already in use"
```powershell
# Find process using port:
netstat -ano | findstr :8501

# Kill it (replace <PID> with actual number):
taskkill /PID <PID> /F
```

### "Module not found" (Python errors)
```powershell
# Install missing dependencies:
pip install six

# Reinstall dependencies:
pip install -r requirements.txt
pip install ollama requests

# If PyTorch issues:
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
# torchaudio is optional - skip if it fails
```

### "No module named 'six'"
```powershell
# Quick fix:
pip install six

# Then restart server:
python main.py
```

### "torchaudio installation failed"
- ✅ **This is OK!** torchaudio is optional
- ✅ Ollama models don't require torchaudio
- ✅ Just skip it and continue
- ✅ Your server will work fine without it

### "GPU not detected"
- ✅ Server works without GPU (just slower)
- ✅ Check: `nvidia-smi`
- ✅ Install NVIDIA drivers if needed
- ⚠️ Warning about CUDA not available is OK if you don't have GPU

### "ERR_ADDRESS_INVALID" or "This site can't be reached"
- ✅ **Use `localhost` NOT `0.0.0.0` in browser!**
- ✅ Correct: `http://localhost:8501/health`
- ❌ Wrong: `http://0.0.0.0:8501/health`
- ✅ `0.0.0.0` is just the bind address - use `localhost` or `127.0.0.1` to access

### "cannot import name 'InterpolationMode'"
```powershell
# This is a torchvision version issue - fix it:
pip install --upgrade torchvision>=0.10.0

# Or reinstall torchvision with compatible version:
pip uninstall torchvision
pip install torchvision --index-url https://download.pytorch.org/whl/cu121

# Then restart server:
python main.py
```

---

## ✅ You're Ready!

If all checkpoints pass, your server is running locally!

---

## 🧪 Optional: Test with Your React App Locally

**Yes! You can test your full app locally before making it worldwide accessible!**

### Step 1: Keep Backend Running
```powershell
# Terminal 1: Keep this running!
cd AI_Agent\multimodal_backend
python main.py
# Server running on: http://localhost:8501
```

### Step 2: Start Your React App
```powershell
# Terminal 2: Start your React app
cd C:\Users\User\Desktop\flow-genius-ai-main
npm run dev
# App runs on: http://localhost:5173
```

### Step 3: Frontend Config (Already Created!)

**✅ Good News:** The API config file is already created at `src/lib/api-config.ts`!

**It's already configured for local testing:**
- ✅ Uses `http://localhost:8501` by default
- ✅ No changes needed for local testing!

**Optional: Create `.env` file** (in project root) for easier configuration:
```env
VITE_API_BASE_URL=http://localhost:8501
VITE_API_KEY=  # Leave empty if security not enabled yet
```

**The config file will automatically use these values!**

### Step 4: Test in Browser

1. **Open your React app:** `http://localhost:5173`
2. **Use AI features** - They'll call your local backend!
3. **Check backend terminal** - You'll see requests coming in

### Local Testing Setup:
```
React App (localhost:5173)
    ↓ API calls
Backend Server (localhost:8501)
    ↓ Processes with AI
Returns response
    ↓
React App displays result
```

**✅ Perfect for testing before going worldwide!**

---

## 🎯 Next Steps

**Option A: Test Locally First (Recommended)**
1. ✅ Test your app locally (above)
2. ✅ Make sure everything works
3. ✅ Then go to `03-CHOOSE_METHOD.md` for worldwide access

**Option B: Go Straight to Worldwide**
1. ✅ Skip local testing
2. ✅ Go to `03-CHOOSE_METHOD.md` to make it accessible

**→ Next Step: Go to `03-CHOOSE_METHOD.md` to pick how to make it worldwide accessible!**

---

**Great progress! 🎉**

