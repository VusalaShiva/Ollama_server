# Backend Environment Variables Guide

## Quick Start

**For local development: No variables needed!** Just run `python main.py`

**For public access:** Create a `.env` file with security variables (see below)

---

## Available Environment Variables

### 🔒 Security (Optional - for public access)

```env
# Enable API key authentication
ENABLE_SECURITY=false

# API Keys (comma-separated)
API_KEYS=your-secret-key-123,another-key-456

# Rate Limiting
RATE_LIMIT_REQUESTS=10
RATE_LIMIT_WINDOW=60
```

### 🤖 Ollama Configuration (Optional)

```env
# Ollama server URL (default: http://localhost:11434)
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

## How to Set Variables

### Method 1: .env File (Recommended)

1. Create `.env` file in `AI_Agent/multimodal_backend/`
2. Add variables:
   ```env
   ENABLE_SECURITY=false
   API_KEYS=key1,key2,key3
   ```
3. Run backend: `python main.py`

### Method 2: System Environment Variables

**Windows PowerShell:**
```powershell
$env:ENABLE_SECURITY="true"
$env:API_KEYS="key1,key2,key3"
```

**Linux/Mac:**
```bash
export ENABLE_SECURITY="true"
export API_KEYS="key1,key2,key3"
```

---

## Generate Secure API Keys

```bash
python -c "import secrets; [print(f'Key {i+1}: {secrets.token_urlsafe(32)}') for i in range(3)]"
```

---

## Default Values

- `ENABLE_SECURITY`: `false` (security disabled)
- `API_KEYS`: `"your-secret-key-123,another-key-456"` (default keys)
- `RATE_LIMIT_REQUESTS`: `10`
- `RATE_LIMIT_WINDOW`: `60`
- `OLLAMA_BASE_URL`: `"http://localhost:11434"`
- `PORT`: `8501`
- `LOG_LEVEL`: `INFO`

---

## Notes

- All variables are **optional** for local development
- Ollama automatically connects to `http://localhost:11434`
- Security is disabled by default
- Only enable security if making backend publicly accessible

