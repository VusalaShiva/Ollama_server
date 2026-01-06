# 📱 Step 6: React App Integration

## 🎯 Connect Your App to Worldwide Server

**Time:** ~10 minutes

---

## ✅ Prerequisites

Before starting:
- [ ] Server is accessible worldwide (Step 4 completed)
- [ ] Security is enabled (Step 5 completed)
- [ ] You have your public URL/API key

---

## 🔧 Step 6.1: Create API Config (2 minutes)

### Create API configuration file:

**File: `src/lib/api-config.ts`**

```typescript
// API Configuration
export const API_CONFIG = {
  // Your public server URL (from Step 4)
  BASE_URL: import.meta.env.VITE_API_BASE_URL || 
    "http://your-ai-server.ddns.net:8501",  // Update with your URL!
  
  // Your API key (from Step 5)
  API_KEY: import.meta.env.VITE_API_KEY || 
    "your-api-key-here"  // Update with your key!
};

// Development vs Production
export const isDevelopment = import.meta.env.DEV;

// API Base URL (switches automatically)
export const getApiUrl = () => {
  if (isDevelopment) {
    return "http://localhost:8501";  // Local dev
  }
  return API_CONFIG.BASE_URL;  // Production (worldwide)
};
```

---

## 🔑 Step 6.2: Create API Service Hook (3 minutes)

### Create custom hook for API calls:

**File: `src/hooks/useRTX4090AI.ts`**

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
      const response = await fetch(`${getApiUrl()}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-API-Key': API_CONFIG.API_KEY  // Security!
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
          throw new Error('Rate limit exceeded. Please try again in a minute.');
        }
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();
      return data;
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Unknown error';
      setError(errorMessage);
      console.error('RTX4090 AI Error:', err);
      return null;
    } finally {
      setLoading(false);
    }
  };

  return { chat, loading, error };
}
```

---

## 🎨 Step 6.3: Use in Components (3 minutes)

### Example Chat Component:

**File: `src/components/AIChat.tsx`**

```typescript
import { useState } from 'react';
import { useRTX4090AI } from '../hooks/useRTX4090AI';

export function AIChat() {
  const [message, setMessage] = useState('');
  const [conversation, setConversation] = useState<Array<{role: string, text: string}>>([]);
  const { chat, loading, error } = useRTX4090AI();

  const handleSend = async () => {
    if (!message.trim() || loading) return;

    const userMessage = message;
    setMessage('');
    
    // Add user message
    setConversation(prev => [...prev, { role: 'user', text: userMessage }]);

    // Get AI response
    const result = await chat({
      prompt: userMessage,
      model: 'qwen2.5:7b'
    });

    if (result) {
      setConversation(prev => [...prev, { role: 'ai', text: result.response }]);
    }
  };

  return (
    <div className="ai-chat">
      <div className="messages">
        {conversation.map((msg, idx) => (
          <div key={idx} className={msg.role}>
            <strong>{msg.role === 'user' ? 'You' : 'AI'}:</strong>
            <p>{msg.text}</p>
          </div>
        ))}
      </div>
      
      {error && <div className="error">Error: {error}</div>}
      
      <div className="input-area">
        <input
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSend()}
          placeholder="Ask AI anything..."
          disabled={loading}
        />
        <button onClick={handleSend} disabled={loading || !message.trim()}>
          {loading ? 'Thinking...' : 'Send'}
        </button>
      </div>
    </div>
  );
}
```

### Example Code Generator:

```typescript
import { useRTX4090AI } from '../hooks/useRTX4090AI';

export function CodeGenerator() {
  const [description, setDescription] = useState('');
  const [code, setCode] = useState('');
  const { chat, loading } = useRTX4090AI();

  const generateCode = async () => {
    const result = await chat({
      prompt: `Write Python code for: ${description}`,
      model: 'codellama:7b',
      task_type: 'code'
    });

    if (result) {
      setCode(result.response);
    }
  };

  return (
    <div>
      <textarea
        value={description}
        onChange={(e) => setDescription(e.target.value)}
        placeholder="Describe what you want the code to do..."
      />
      <button onClick={generateCode} disabled={loading}>
        {loading ? 'Generating...' : 'Generate Code'}
      </button>
      {code && <pre>{code}</pre>}
    </div>
  );
}
```

---

## 🔐 Step 6.4: Environment Variables (2 minutes)

### Create `.env` file:

**File: `.env`** (in project root, add to `.gitignore`!)

```env
# Production API URL (your worldwide server)
VITE_API_BASE_URL=http://your-ai-server.ddns.net:8501

# API Key (keep secret!)
VITE_API_KEY=your-api-key-here
```

### Add to `.gitignore`:

```
.env
.env.local
.env.production
```

**Important:** Never commit API keys to git!

---

## 🎯 Step 6.5: Update Existing Components (Optional)

If you have existing API calls, update them:

### Before:
```typescript
const response = await fetch('http://localhost:8501/chat', {
  method: 'POST',
  body: JSON.stringify({ prompt })
});
```

### After:
```typescript
import { getApiUrl, API_CONFIG } from '../lib/api-config';

const response = await fetch(`${getApiUrl()}/chat`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-API-Key': API_CONFIG.API_KEY
  },
  body: JSON.stringify({ prompt })
});
```

---

## ✅ Integration Checklist

Verify everything works:
- [ ] API config file created
- [ ] Custom hook created
- [ ] Components use the hook
- [ ] Environment variables set
- [ ] API key included in requests
- [ ] Error handling works
- [ ] Loading states work
- [ ] Can communicate with server

---

## 🧪 Step 6.6: Test Integration (2 minutes)

### Test Locally First:

1. **Start your server:**
   ```powershell
   python main.py
   ```

2. **Start React app:**
   ```powershell
   npm run dev
   ```

3. **Test chat feature**
   - Send a message
   - Should get AI response
   - Check for errors

### Test with Worldwide Server:

1. **Make sure server is accessible** (Step 4)
2. **Update `.env` with public URL**
3. **Restart React app**
4. **Test from app**
5. **Test from different network** (phone on mobile data)

---

## 🆘 Troubleshooting

### "Invalid API key"
- ✅ Check API key in `.env` matches server
- ✅ Verify header name: `X-API-Key`
- ✅ Check server has security enabled

### "Connection refused"
- ✅ Verify server URL is correct
- ✅ Check server is running
- ✅ Test URL in browser first

### "CORS errors"
- ✅ Server already has CORS enabled
- ✅ Check server is accessible
- ✅ Verify URL format (http://, not https:// unless ngrok)

### "Rate limit exceeded"
- ✅ Too many requests
- ✅ Wait 60 seconds
- ✅ Check rate limit settings

---

## 🎉 You're Connected!

Your React app is now connected to your worldwide AI server!

**→ Next Step: Go to `07-TESTING_TROUBLESHOOTING.md` to test everything!**

---

**Perfect! Your app is ready! 🚀**

