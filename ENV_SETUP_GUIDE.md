# 🔧 Backend Environment Variables Setup - Complete Guide

## ✅ Quick Setup (Recommended)

### Step 1: Create .env File

1. Navigate to `AI_Agent/multimodal_backend/`
2. Copy the example file:
   ```bash
   # Windows
   copy .env.example .env
   
   # Linux/Mac
   cp .env.example .env
   ```
3. Edit `.env` and update values as needed (all are optional for local development)

### Step 2: Done! ✅

The backend automatically loads `.env` file when you run:
```bash
python main.py
```

**Note:** For local development, you don't need to set any variables! The backend works out of the box with Ollama.

---

## 📋 Available Environment Variables

### 🔒 Security (Optional - for public access only)

```env
# Enable API key authentication (true/false)
# Only needed if making backend publicly accessible
ENABLE_SECURITY=false

# API Keys (comma-separated)
# Generate with: python -c "import secrets; print(secrets.token_urlsafe(32))"
API_KEYS=your-secret-key-123,another-key-456

# Rate Limiting
RATE_LIMIT_REQUESTS=10      # Max requests per window
RATE_LIMIT_WINDOW=60        # Time window in seconds
```

### 🤖 Ollama Configuration (Optional)

```env
# Ollama server URL (default: http://localhost:11434)
# Only change if Ollama is on different host/port
OLLAMA_BASE_URL=http://localhost:11434
```

### ⚙️ Server Configuration (Optional)

```env
# Backend port (default: 8501)
PORT=8501

# Log level (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL=INFO
```

---

## 📁 Solution 1: Use .env File (Recommended for Local)

### Step 1: Create .env File

1. Navigate to `AI_Agent/multimodal_backend/`
2. Create a new file named `.env` (no extension, just `.env`)
3. Add variables as needed (see example above)

**For local development, you can leave it empty!** The backend works without any variables.

### Step 2: Install python-dotenv (Already in requirements.txt)

```bash
cd AI_Agent/multimodal_backend
pip install -r requirements.txt
```

### Step 3: Done! ✅

Now just run your Python backend normally:
```bash
python main.py
```

The `.env` file will be automatically loaded - **no need to set variables every time!**

---

## 🌐 Solution 2: System Environment Variables (Alternative)

If you prefer system-wide setup:

### Windows PowerShell:

```powershell
# Set security variables (if needed)
$env:ENABLE_SECURITY="true"
$env:API_KEYS="key1,key2,key3"
$env:RATE_LIMIT_REQUESTS="10"
$env:RATE_LIMIT_WINDOW="60"

# Set Ollama URL (if different)
$env:OLLAMA_BASE_URL="http://localhost:11434"

# Set server config
$env:PORT="8501"
$env:LOG_LEVEL="INFO"
```

### Windows (Permanent - System Settings):

1. Press `Win + R`, type `sysdm.cpl`, press Enter
2. **Advanced** tab → **Environment Variables**
3. Under **User variables**, click **New**
4. Add variables as needed (e.g., `ENABLE_SECURITY`, `API_KEYS`, etc.)
5. Click OK, then **restart your terminal/IDE**

### Linux/Mac:

```bash
# Add to ~/.bashrc or ~/.zshrc
export ENABLE_SECURITY="true"
export API_KEYS="key1,key2,key3"
export RATE_LIMIT_REQUESTS="10"
export RATE_LIMIT_WINDOW="60"
export OLLAMA_BASE_URL="http://localhost:11434"
export PORT="8501"
export LOG_LEVEL="INFO"
```

---

## 🚀 For Production Deployment

When you deploy, set environment variables in your **hosting platform**:

### Option A: Railway.app

1. Go to your project → **Variables** tab
2. Add:
   ```env
   ENABLE_SECURITY=true
   API_KEYS=your-secret-key-1,your-secret-key-2
   RATE_LIMIT_REQUESTS=10
   RATE_LIMIT_WINDOW=60
   PORT=8501
   ```

### Option B: Render.com

1. Go to your service → **Environment** tab
2. Add the same variables as above

### Option C: Heroku

```bash
heroku config:set ENABLE_SECURITY=true
heroku config:set API_KEYS=key1,key2,key3
heroku config:set RATE_LIMIT_REQUESTS=10
heroku config:set RATE_LIMIT_WINDOW=60
heroku config:set PORT=8501
```

### Option D: Docker

In your `docker-compose.yml`:
```yaml
environment:
  - ENABLE_SECURITY=true
  - API_KEYS=key1,key2,key3
  - RATE_LIMIT_REQUESTS=10
  - RATE_LIMIT_WINDOW=60
  - PORT=8501
  - OLLAMA_BASE_URL=http://ollama:11434  # If Ollama in separate container
```

### Option E: VPS/Server

Create `.env` file in `AI_Agent/multimodal_backend/` with your variables.

---

## 📝 Summary

| Scenario | Solution | Required Variables |
|----------|----------|-------------------|
| **Local Development** | `.env` file (or none!) | ❌ None required |
| **Local Development (Alt)** | System env vars | ❌ None required |
| **Public Access** | `.env` file | ✅ `ENABLE_SECURITY=true`, `API_KEYS=...` |
| **Production Deployment** | Hosting platform env vars | ✅ Security variables |

## 🎯 Quick Reference

### For Local Development:
**No variables needed!** Just run:
```bash
python main.py
```

### For Public Access:
Create `.env` file:
```env
ENABLE_SECURITY=true
API_KEYS=your-secret-key-1,your-secret-key-2
```

### Generate Secure API Keys:
```bash
python -c "import secrets; [print(f'Key {i+1}: {secrets.token_urlsafe(32)}') for i in range(3)]"
```

**That's it!** The backend automatically loads `.env` file when present. ✅

