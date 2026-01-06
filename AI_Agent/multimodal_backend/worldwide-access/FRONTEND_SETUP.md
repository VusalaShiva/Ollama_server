# 📱 FRONTEND Setup Guide - React App Integration

## 🎯 This Guide is for Frontend (React App) Setup

**What you're setting up:** Your React app that connects to the backend

**What this is NOT:** Backend/server setup (see `BACKEND_SETUP.md`)

---

## 📍 Frontend Location

```
src/  (Your React app root)
```

This is where ALL frontend code lives.

---

## 🎯 Quick Overview

Your React app needs to:
1. ✅ Connect to your backend server
2. ✅ Send API requests
3. ✅ Include API key in requests
4. ✅ Display AI responses

**That's it!** Simple API calls.

---

## 🚀 Step 1: API Configuration

### File: `src/lib/api-config.ts` ✅ Already Created!

The API config file is already created at `src/lib/api-config.ts`!

**Current configuration:**
- ✅ Defaults to `http://localhost:8501` for local testing
- ✅ Automatically uses environment variables if set
- ✅ Includes helper functions for API calls

### Update for Your Backend:

**Option A: Use Environment Variables (Recommended)**

Create `.env` file in project root:
```env
# For local testing:
VITE_API_BASE_URL=http://localhost:8501
VITE_API_KEY=

# For production (after worldwide setup):
# VITE_API_BASE_URL=http://your-backend-url:8501
# VITE_API_KEY=your-api-key-here
```

**Option B: Edit Config File Directly**

Edit `src/lib/api-config.ts`:
```typescript
export const API_CONFIG = {
  BASE_URL: "http://your-backend-url:8501",  // ← Update this!
  API_KEY: "your-api-key-here"  // ← Update this!
};
```

**For local testing:** No changes needed! It already uses `localhost:8501`.

---

## 🔧 Step 2: Create API Hook (Optional - Can Use Config Directly)

You can use the API config directly, or create a hook for easier use:

### File: `src/hooks/useRTX4090AI.ts`

```typescript
import { useState } from 'react';
import { API_CONFIG, getApiUrl } from '../lib/api-config';

interface ChatRequest {
  prompt: string;
  model?: string;
  task_type?: string;
  temperature?: number;
}

interface ChatResponse {
  response: string;
  model: string;
  status: string;
  processing_time: number;
}

export function useRTX4090AI() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const chat = async (request: ChatRequest): Promise<ChatResponse | null> => {
    setLoading(true);
    setError(null);

    try {
      // Call your BACKEND server
      const response = await fetch(`${getApiUrl()}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-API-Key': API_CONFIG.API_KEY  // Include API key!
        },
        body: JSON.stringify({
          prompt: request.prompt,
          model: request.model || 'qwen2.5:7b',
          task_type: request.task_type,
          temperature: request.temperature || 0.7,
        }),
      });

      if (!response.ok) {
        if (response.status === 401) {
          throw new Error('Invalid API key');
        }
        if (response.status === 429) {
          throw new Error('Rate limit exceeded. Please try again.');
        }
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();
      return data;
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Unknown error';
      setError(errorMessage);
      console.error('Backend API Error:', err);
      return null;
    } finally {
      setLoading(false);
    }
  };

  return { chat, loading, error };
}
```

---

## 🎨 Step 3: Use in Your Components

### Example: Chat Component

```typescript
// src/components/AIChat.tsx
import { useState } from 'react';
import { useRTX4090AI } from '../hooks/useRTX4090AI';

export function AIChat() {
  const [message, setMessage] = useState('');
  const [response, setResponse] = useState('');
  const { chat, loading, error } = useRTX4090AI();

  const handleSend = async () => {
    if (!message.trim() || loading) return;

    // Call your BACKEND
    const result = await chat({
      prompt: message,
      model: 'qwen2.5:7b'
    });

    if (result) {
      setResponse(result.response);
    }
  };

  return (
    <div>
      <input
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="Ask AI..."
      />
      <button onClick={handleSend} disabled={loading}>
        {loading ? 'Sending to backend...' : 'Send'}
      </button>
      
      {error && <div>Error: {error}</div>}
      {response && <div>AI: {response}</div>}
    </div>
  );
}
```

---

## 🔐 Step 4: Environment Variables

### File: `.env` (in React app root)

```env
# Your backend server URL (from BACKEND setup)
VITE_API_BASE_URL=http://your-backend-url:8501

# Your API key (from BACKEND security setup)
VITE_API_KEY=your-api-key-here
```

**Important:** Add `.env` to `.gitignore` (never commit API keys!)

---

## 🚀 Step 5: Deploy Your Frontend

### Build Your App:

```powershell
# Build for production:
npm run build

# Creates: dist/ folder with static files
```

### Deploy to Hosting:

**Option 1: Vercel (Recommended)**
```powershell
npm install -g vercel
vercel
```

**Option 2: Netlify**
```powershell
npm install -g netlify-cli
netlify deploy --prod
```

**Option 3: Any Static Hosting**
- Upload `dist/` folder
- Done!

---

## 🔗 How Frontend Connects to Backend

```
User opens your React app
    ↓
User types message
    ↓
React app calls: fetch('http://YOUR_BACKEND_URL:8501/chat')
    ↓
Request goes to your RTX 4090 PC (backend)
    ↓
Backend processes with AI models
    ↓
Backend returns response
    ↓
React app displays result to user
```

---

## ✅ Frontend Checklist

Before deploying your app:

- [ ] API config file created (`src/lib/api-config.ts`)
- [ ] API hook created (`src/hooks/useRTX4090AI.ts`)
- [ ] Backend URL updated (your actual backend URL)
- [ ] API key configured (your actual API key)
- [ ] Components use the hook
- [ ] Environment variables set (`.env` file)
- [ ] `.env` added to `.gitignore`
- [ ] App tested locally
- [ ] App deployed to hosting

---

## 🎯 Frontend Files Structure

```
src/
├── lib/
│   └── api-config.ts        ← Backend URL & API key
├── hooks/
│   └── useRTX4090AI.ts      ← API calls to backend
├── components/
│   └── AIChat.tsx           ← Uses backend via hook
└── .env                     ← Backend connection config
```

---

## 🆘 Frontend Troubleshooting

### "Cannot connect to backend"
- ✅ Check backend URL is correct
- ✅ Verify backend is running
- ✅ Test backend directly: `http://YOUR_BACKEND_URL:8501/health`

### "Invalid API key"
- ✅ Check API key matches backend
- ✅ Verify header name: `X-API-Key`
- ✅ Check `.env` file is loaded

### "CORS errors"
- ✅ Backend has CORS enabled (already done)
- ✅ Check backend URL format (http:// or https://)
- ✅ Verify backend is accessible

---

## 📋 Deployment Flow

### Development:
```
Frontend (localhost:5173) → Backend (localhost:8501)
```

### Production:
```
Frontend (Vercel/Netlify) → Backend (your-rtx4090-pc:8501)
```

**Both can work simultaneously!**

---

## 🎯 Key Points

**This is FRONTEND setup only!**

- ✅ React app code
- ✅ API configuration
- ✅ User interface
- ✅ Deployed to Vercel/Netlify/etc.
- ❌ NOT your backend server
- ❌ NOT AI models

**Backend must be running separately!**

---

## 📚 Next Steps

1. **Backend not setup yet?** → See `BACKEND_SETUP.md`
2. **Need help connecting?** → See `06-REACT_INTEGRATION.md`
3. **Testing issues?** → See `07-TESTING_TROUBLESHOOTING.md`

---

## ✅ Summary

| What | Where | Example |
|------|-------|---------|
| **Backend URL** | `src/lib/api-config.ts` | `http://your-server:8501` |
| **API Key** | `src/lib/api-config.ts` | `your-secret-key` |
| **API Calls** | `src/hooks/useRTX4090AI.ts` | `fetch('/chat')` |
| **UI Components** | `src/components/` | Your React components |

---

**Frontend setup complete! Your app is ready! 🎉**

