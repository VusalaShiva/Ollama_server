# 🚀 Quick Start Guide

## 🎯 What Are You Setting Up?

This project has **2 parts**:

1. **🖥️ BACKEND (Server)** - AI server on RTX 4090 PC
2. **📱 FRONTEND (App)** - Your React application

---

## 🖥️ BACKEND Quick Start (RTX 4090 Server)

**Location:** `AI_Agent/multimodal_backend/`

### 3 Steps:

```powershell
# 1. Install dependencies
cd AI_Agent\multimodal_backend
pip install -r requirements.txt

# Install missing dependencies (if needed):
pip install six

# Install GPU PyTorch (optional):
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
# Note: torchaudio is optional - skip if it fails

# Install Ollama client:
pip install ollama requests

# 2. Download AI models
ollama pull qwen2.5:7b
ollama pull mistral:7b
ollama pull codellama:7b

# 3. Start server
python main.py

# Server runs on: http://localhost:8501
```

**Detailed guide:** `worldwide-access/BACKEND_SETUP.md`

---

## 📱 FRONTEND Quick Start (React App)

**Location:** `src/` (your React app)

### 3 Steps:

1. **Create API config** (`src/lib/api-config.ts`):
```typescript
export const API_CONFIG = {
  BASE_URL: "http://YOUR_BACKEND_URL:8501",
  API_KEY: "your-api-key"
};
```

2. **Create API hook** (`src/hooks/useRTX4090AI.ts`):
```typescript
// Use the hook provided in FRONTEND_SETUP.md
```

3. **Use in components**:
```typescript
const { chat, loading } = useRTX4090AI();
const result = await chat({ prompt: "Hello!" });
```

**Detailed guide:** `worldwide-access/FRONTEND_SETUP.md`

---

## 🔗 Connect Them

### Development:
```
Frontend (localhost:5173) → Backend (localhost:8501)
```

### Production:
```
Frontend (Vercel) → Backend (your-rtx4090-pc:8501)
```

---

## 📚 Full Documentation

- **Backend setup:** `worldwide-access/BACKEND_SETUP.md`
- **Frontend setup:** `worldwide-access/FRONTEND_SETUP.md`
- **Structure explained:** `DEPLOYMENT_STRUCTURE.md`

---

**That's it! 🎉**

