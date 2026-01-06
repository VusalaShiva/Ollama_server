# 🔒 Step 5: Security Setup (REQUIRED!)

## ⚠️ CRITICAL: Don't Skip This Step!

**Before making your server public, you MUST enable security!**

**Time:** ~15 minutes

---

## 🎯 Why Security is Critical

Without security, anyone can:
- ❌ Use your server (costs you GPU resources)
- ❌ Abuse your API (spam requests)
- ❌ Access your models without permission
- ❌ Potentially cause damage

**Protect your server!** 🔒

---

## ✅ Step 5.1: Enable Security in main.py (5 minutes)

### Edit `main.py`:

```python
# At the top of main.py, add:
import os
from services.security import require_api_key, rate_limit

# Enable security (set to true for production)
ENABLE_SECURITY = os.getenv("ENABLE_SECURITY", "true").lower() == "true"
```

### Update `/chat` endpoint:

```python
@app.post("/chat", response_model=ChatResponse)
@require_api_key if ENABLE_SECURITY else lambda f: f  # Add this line
@rate_limit(max_requests=10, window_seconds=60) if ENABLE_SECURITY else lambda f: f  # Add this line
async def chat_endpoint(request: ChatRequest):
    # ... existing code (no changes needed)
```

**✅ Checkpoint:** Security decorators added!

---

## 🔑 Step 5.2: Generate API Keys (2 minutes)

### Generate Secure Keys:

```python
# Run this Python script:
import secrets

# Generate 3 keys:
for i in range(3):
    key = secrets.token_urlsafe(32)
    print(f"API Key {i+1}: {key}")
```

**Example output:**
```
API Key 1: xK8mN3pQ9vR2sT5wY7zA1bC4dE6fG8hI0jK
API Key 2: aB3cD5eF7gH9iJ1kL2mN4oP6qR8sT0uV2wX
API Key 3: yZ1aB3cD5eF7gH9iJ1kL2mN4oP6qR8sT0uV
```

**Write these down securely!** You'll need them.

**✅ Checkpoint:** You have API keys!

---

## 📝 Step 5.3: Set API Keys (3 minutes)

### Option A: Environment Variable (Recommended)

**Windows PowerShell:**
```powershell
$env:API_KEYS="key1,key2,key3"
$env:ENABLE_SECURITY="true"
```

**Create `.env` file** (better for permanent):
```env
# In AI_Agent/multimodal_backend/.env
API_KEYS=your-key-1,your-key-2,your-key-3
ENABLE_SECURITY=true
```

### Option B: Edit security.py

```python
# In services/security.py, update:
self.valid_api_keys = [
    "your-key-1",
    "your-key-2",
    "your-key-3"
]
```

**✅ Checkpoint:** API keys configured!

---

## 🧪 Step 5.4: Test Security (2 minutes)

### Test 1: Without API Key (Should Fail)
```powershell
curl -X POST http://localhost:8501/chat -H "Content-Type: application/json" -d "{\"prompt\":\"Hello\"}"

# Should return: 401 Unauthorized
```

### Test 2: With API Key (Should Work)
```powershell
curl -X POST http://localhost:8501/chat -H "Content-Type: application/json" -H "X-API-Key: your-key-1" -d "{\"prompt\":\"Hello\",\"model\":\"qwen2.5:7b\"}"

# Should return: Successful response
```

**✅ Checkpoint:** Security is working!

---

## 📱 Step 5.5: Update Your React App (3 minutes)

### Add API Key to Requests:

```typescript
// In your React app:
const API_KEY = "your-key-1"; // Store securely!

const response = await fetch(`${API_BASE_URL}/chat`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-API-Key': API_KEY  // Add this header!
  },
  body: JSON.stringify({
    prompt: message,
    model: 'qwen2.5:7b'
  })
});
```

### Store API Key Securely:

**Option A: Environment Variable:**
```typescript
// In .env file (don't commit to git!):
VITE_API_KEY=your-key-1

// In code:
const API_KEY = import.meta.env.VITE_API_KEY;
```

**Option B: Config File:**
```typescript
// config.ts (add to .gitignore):
export const API_KEY = "your-key-1";
```

**✅ Checkpoint:** React app includes API key!

---

## 🛡️ Step 5.6: Rate Limiting (Already Enabled!)

Rate limiting is already enabled with:
- **10 requests per minute** per IP address
- Prevents abuse
- Protects your GPU

**Customize if needed:**
```python
@rate_limit(max_requests=20, window_seconds=60)  # 20 requests/min
```

**✅ Checkpoint:** Rate limiting is active!

---

## 🎯 Security Checklist

Verify everything:
- [ ] Security decorators added to endpoints
- [ ] API keys generated (3 keys)
- [ ] API keys configured (environment or file)
- [ ] Test without key fails (401)
- [ ] Test with key works (200)
- [ ] React app updated with API key
- [ ] API key stored securely (not in git)

---

## 🔑 API Key Management

### Assign Keys to Users:

1. **Generate unique key per user/team**
2. **Share securely** (not via email/chat)
3. **Track usage** (optional, add logging)
4. **Rotate regularly** (change every 3-6 months)

### Revoke Keys:

```python
# Edit environment variable or security.py
# Remove the key from valid_api_keys list
# Restart server
```

---

## 📊 Monitoring Security

### Check Logs:

```python
# Server logs show:
# - Requests with/without API keys
# - Rate limit violations
# - Failed authentication attempts
```

### Monitor Usage:

- Check server logs regularly
- Watch for unusual patterns
- Monitor GPU usage
- Track request counts

---

## 🆘 Troubleshooting

### "Invalid API key" error
- ✅ Check key matches exactly (no spaces)
- ✅ Verify key in environment variable
- ✅ Check header name: `X-API-Key` (case-sensitive)
- ✅ Restart server after changing keys

### "Rate limit exceeded"
- ✅ Too many requests from same IP
- ✅ Wait 60 seconds and try again
- ✅ Increase limit if legitimate use

### Security not working
- ✅ Verify decorators are uncommented
- ✅ Check `ENABLE_SECURITY=true`
- ✅ Restart server after changes
- ✅ Check imports are correct

---

## ⚠️ Important Reminders

### DO:
- ✅ Use strong, random API keys (32+ characters)
- ✅ Store keys securely (environment variables)
- ✅ Don't commit keys to git
- ✅ Rotate keys regularly
- ✅ Monitor usage
- ✅ Use rate limiting

### DON'T:
- ❌ Share keys publicly
- ❌ Use simple passwords as keys
- ❌ Commit keys to version control
- ❌ Share keys via insecure channels
- ❌ Skip rate limiting

---

## ✅ You're Secure!

Your server is now protected with authentication and rate limiting!

**→ Next Step: Go to `06-REACT_INTEGRATION.md` to connect your app!**

---

**Excellent! Your server is secure! 🔒✅**

