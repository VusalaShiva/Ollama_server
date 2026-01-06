# 🧪 Local Testing Guide

## ✅ Yes! You Can Test Everything Locally!

**Perfect for testing before making it accessible worldwide!**

---

## 🎯 What You'll Test

- ✅ Backend server running
- ✅ React app connecting to backend
- ✅ AI features working
- ✅ Full user experience

---

## 📋 Prerequisites

Before starting, make sure:
- [ ] Backend server is running (`python main.py`)
- [ ] Backend accessible at `http://localhost:8501/health`
- [ ] React app code is ready

---

## 🖥️ Step 1: Start Backend (Terminal 1)

```powershell
# Navigate to backend:
cd AI_Agent\multimodal_backend

# Start server:
python main.py

# You should see:
# INFO:     Uvicorn running on http://0.0.0.0:8501
```

**Keep this terminal open!** Backend must keep running.

**✅ Verify:** Open `http://localhost:8501/health` in browser - should work!

---

## 📱 Step 2: Configure Frontend for Local Backend

### Create/Update API Config

**File: `src/lib/api-config.ts`** (Already created for you!)

The file is already created at `src/lib/api-config.ts` with the correct configuration.

**For local testing, it's already set to:**
```typescript
BASE_URL: "http://localhost:8501"
```

**Optional: Create `.env` file** (in project root):
```env
VITE_API_BASE_URL=http://localhost:8501
VITE_API_KEY=  # Leave empty if security not enabled
```

The config file will automatically use `.env` values if they exist!

### Create API Hook (if not exists)

**File: `src/hooks/useRTX4090AI.ts`**

```typescript
import { useState } from 'react';
import { API_CONFIG, getApiUrl } from '../lib/api-config';

interface ChatRequest {
  prompt: string;
  model?: string;
}

interface ChatResponse {
  response: string;
  model: string;
  status: string;
}

export function useRTX4090AI() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const chat = async (request: ChatRequest): Promise<ChatResponse | null> => {
    setLoading(true);
    setError(null);

    try {
      const headers: HeadersInit = {
        'Content-Type': 'application/json',
      };
      
      // Add API key only if configured
      if (API_CONFIG.API_KEY) {
        headers['X-API-Key'] = API_CONFIG.API_KEY;
      }

      const response = await fetch(`${getApiUrl()}/chat`, {
        method: 'POST',
        headers,
        body: JSON.stringify({
          prompt: request.prompt,
          model: request.model || 'qwen2.5:7b',
        }),
      });

      if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();
      return data;
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Unknown error';
      setError(errorMessage);
      return null;
    } finally {
      setLoading(false);
    }
  };

  return { chat, loading, error };
}
```

---

## 🚀 Step 3: Start React App (Terminal 2)

```powershell
# Navigate to project root:
cd C:\Users\User\Desktop\flow-genius-ai-main

# Start React app:
npm run dev

# You should see:
# Local: http://localhost:5173
```

**Keep this terminal open too!**

---

## 🧪 Step 4: Test in Browser

### Test 1: Open Your App
1. Open browser: `http://localhost:5173`
2. Navigate to AI features
3. Try sending a message

### Test 2: Check Backend Logs
Look at Terminal 1 (backend) - you should see:
```
INFO:     POST /chat
INFO:     Processing request...
```

### Test 3: Verify Response
- App should show AI response
- Backend terminal shows processing
- No errors in browser console

---

## 🔍 Troubleshooting Local Testing

### "Cannot connect to backend"
- ✅ Check backend is running (`python main.py`)
- ✅ Verify `http://localhost:8501/health` works
- ✅ Check API URL in `api-config.ts` is `http://localhost:8501`

### "CORS errors"
- ✅ Backend has CORS enabled (already done)
- ✅ Check backend is running
- ✅ Verify URL format (http:// not https://)

### "401 Unauthorized"
- ✅ If security enabled, add API key to `api-config.ts`
- ✅ Or disable security temporarily for testing

### "No response"
- ✅ Check backend terminal for errors
- ✅ Check browser console for errors
- ✅ Verify Ollama models are downloaded

---

## ✅ Local Testing Checklist

- [ ] Backend running (`python main.py`)
- [ ] Backend accessible (`http://localhost:8501/health`)
- [ ] React app running (`npm run dev`)
- [ ] API config points to `http://localhost:8501`
- [ ] Can send requests from app
- [ ] Backend receives requests (see terminal)
- [ ] App displays responses
- [ ] No errors in console

---

## 🎯 What You're Testing

### Backend:
- ✅ Server starts correctly
- ✅ Endpoints respond
- ✅ AI models work
- ✅ Processing requests

### Frontend:
- ✅ Connects to backend
- ✅ Sends requests correctly
- ✅ Displays responses
- ✅ Error handling works

### Integration:
- ✅ Full flow works
- ✅ User experience is good
- ✅ Ready for production

---

## 🚀 After Local Testing

Once local testing works:

1. **You're confident everything works!** ✅
2. **Then make it worldwide:** See `03-CHOOSE_METHOD.md`
3. **Update API URL:** Change to your public URL
4. **Deploy frontend:** Deploy to Vercel/Netlify

---

## 📊 Local vs Production

### Local Testing:
```
Frontend: http://localhost:5173
Backend:  http://localhost:8501
```

### Production:
```
Frontend: https://your-app.vercel.app
Backend:  http://your-rtx4090-pc:8501
```

**Same code, different URLs!**

---

## 💡 Pro Tips

1. **Test locally first** - Catch issues early
2. **Keep both terminals open** - Backend + Frontend
3. **Check browser console** - See any errors
4. **Check backend terminal** - See requests
5. **Test all features** - Make sure everything works

---

**Local testing is the best way to verify everything works! 🎉**

