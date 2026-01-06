# 🔧 Supabase Edge Functions - Python Backend Setup Guide

## 🚨 Problem

Supabase Edge Functions run on **remote servers** and **cannot access `localhost`**. When your Edge Function tries to connect to `http://localhost:8501`, it fails because:

- Edge Functions run on Supabase's servers (not your local machine)
- `localhost` refers to the Supabase server, not your computer
- You need a **publicly accessible URL** for your Python backend

## ✅ Solution: Make Backend Publicly Accessible

### Option 1: Using ngrok (Quickest - For Testing)

1. **Install ngrok**: https://ngrok.com/download

2. **Start your Python backend**:
   ```bash
   cd AI_Agent/multimodal_backend
   python main.py
   ```

3. **In a new terminal, start ngrok**:
   ```bash
   ngrok http 8501
   ```

4. **Copy the HTTPS URL** (e.g., `https://abc123.ngrok.io`)

5. **Set Supabase secret**:
   ```bash
   supabase secrets set PYTHON_BACKEND_URL=https://abc123.ngrok.io
   ```

6. **Verify**:
   ```bash
   supabase secrets list
   ```

**Note**: Free ngrok URLs change on restart. For production, use a static domain or deploy your backend.

---

### Option 2: Using Cloudflare Tunnel (Free & Permanent)

1. **Install cloudflared**: https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/

2. **Create tunnel**:
   ```bash
   cloudflared tunnel create flow-genius-backend
   ```

3. **Create config file** (`~/.cloudflared/config.yml`):
   ```yaml
   tunnel: <tunnel-id>
   credentials-file: ~/.cloudflared/<tunnel-id>.json
   
   ingress:
     - hostname: your-backend.yourdomain.com
       service: http://localhost:8501
     - service: http_status:404
   ```

4. **Run tunnel**:
   ```bash
   cloudflared tunnel run flow-genius-backend
   ```

5. **Set Supabase secret**:
   ```bash
   supabase secrets set PYTHON_BACKEND_URL=https://your-backend.yourdomain.com
   ```

---

### Option 3: Deploy Backend to Public Server

Deploy your Python backend to:
- **Railway.app** (recommended)
- **Render.com**
- **Fly.io**
- **Your own VPS**

Then set the Supabase secret to your deployed URL:
```bash
supabase secrets set PYTHON_BACKEND_URL=https://your-backend.railway.app
```

---

## 🔐 Setting Supabase Secrets

### Method 1: Using Supabase CLI

```bash
# Set the backend URL
supabase secrets set PYTHON_BACKEND_URL=https://your-public-url.com

# Verify it's set
supabase secrets list
```

### Method 2: Using Supabase Dashboard

1. Go to your Supabase project dashboard
2. Navigate to **Project Settings** → **Edge Functions** → **Secrets**
3. Click **Add new secret**
4. Name: `PYTHON_BACKEND_URL`
5. Value: Your publicly accessible backend URL
6. Click **Save**

---

## 🧪 Testing the Connection

After setting the secret, test it:

1. **Check if backend is accessible**:
   ```bash
   curl https://your-public-url.com/health
   ```

2. **Test from Supabase Edge Function**:
   The function will automatically use the `PYTHON_BACKEND_URL` secret.

---

## 📋 Required Environment Variables

### For Supabase Edge Functions:

| Variable | Description | Example |
|----------|-------------|---------|
| `PYTHON_BACKEND_URL` | Public URL to your Python backend | `https://abc123.ngrok.io` |
| `GEMINI_API_KEY` | (Optional) For Gemini fallback | `your-gemini-api-key` |

### For Python Backend:

See `ENV_SETUP_GUIDE.md` for Python backend environment variables.

---

## 🚀 Quick Start Checklist

- [ ] Python backend is running on port 8501
- [ ] Backend is publicly accessible (ngrok/cloudflare/deployed)
- [ ] `PYTHON_BACKEND_URL` secret is set in Supabase
- [ ] Test connection works: `curl https://your-url.com/health`

---

## ⚠️ Common Issues

### Issue: "Connection refused" or "localhost won't work"

**Solution**: Make sure `PYTHON_BACKEND_URL` points to a **public URL**, not `localhost`.

### Issue: "Timeout" errors

**Solution**: 
- Increase timeout in code (already set to 8s)
- Check if your backend is slow to respond
- Ensure backend is actually running and accessible

### Issue: ngrok URL changes

**Solution**: 
- Use ngrok's static domain (paid plan)
- Or use Cloudflare Tunnel (free, permanent)
- Or deploy to a permanent hosting service

---

## 📚 Additional Resources

- [Supabase Secrets Documentation](https://supabase.com/docs/guides/functions/secrets)
- [ngrok Documentation](https://ngrok.com/docs)
- [Cloudflare Tunnel Documentation](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/)

