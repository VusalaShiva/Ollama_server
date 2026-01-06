# 🏠 Local Development Setup Guide

## Quick Start for Local Development

For **local development only**, you don't need ngrok or public URLs! Here's the simple setup:

---

## ⚠️ Prerequisites

**Docker Desktop is REQUIRED** for local Supabase development.

### Install Docker Desktop

1. **Download Docker Desktop for Windows:**
   - Visit: https://docs.docker.com/desktop/install/windows-install/
   - Download and install Docker Desktop

2. **Start Docker Desktop:**
   - Open Docker Desktop application
   - Wait for it to fully start (whale icon in system tray should be steady)
   - Make sure it says "Docker Desktop is running"

3. **Verify Docker is running:**
   ```powershell
   docker --version
   ```
   You should see Docker version information.

---

## ✅ Step 1: Start Local Supabase

```powershell
# Make sure you're in the project root
cd C:\Users\User\Desktop\flow-genius-ai-main

# Start local Supabase instance (requires Docker Desktop to be running)
supabase start
```

**If you see an error about Docker:**
- Make sure Docker Desktop is installed and running
- Try restarting Docker Desktop
- Run PowerShell as Administrator if needed

This will start:
- Local Supabase database
- Local Edge Functions (can access localhost!)
- Local API at `http://127.0.0.1:54321`

---

## ✅ Step 2: Start Python Backend

```bash
# In a new terminal
cd AI_Agent\multimodal_backend

# Start the backend
python main.py
```

The backend will run on `http://localhost:8501`

---

## ✅ Step 3: Set Local Secret (Optional)

The code automatically detects local development and uses `http://localhost:8501` by default.

**Optional**: If you want to explicitly set it:

```bash
supabase secrets set PYTHON_BACKEND_URL=http://localhost:8501
```

---

## ✅ Step 4: Start Frontend

```bash
# In a new terminal
npm run dev
```

---

## 🎯 That's It!

Your app is now running locally:
- **Frontend**: `http://localhost:5173` (or your Vite port)
- **Python Backend**: `http://localhost:8501`
- **Supabase Local**: `http://127.0.0.1:54321`
- **Edge Functions**: Can access `localhost:8501` ✅

---

## 🔍 How It Works

The code automatically detects local development by checking if `SUPABASE_URL` contains `localhost` or `127.0.0.1`. When running locally:

- ✅ `localhost:8501` is **allowed**
- ✅ Defaults to `http://localhost:8501` if `PYTHON_BACKEND_URL` is not set
- ✅ No need for ngrok or public URLs

---

## 📋 Local Development Checklist

- [ ] Supabase is running: `supabase start`
- [ ] Python backend is running: `python main.py` (in `AI_Agent/multimodal_backend`)
- [ ] Frontend is running: `npm run dev`
- [ ] Ollama is installed and models are downloaded
- [ ] (Optional) Set `PYTHON_BACKEND_URL=http://localhost:8501` secret

---

## 🚨 Troubleshooting

### Issue: "Docker client must be run with elevated privileges" or "Docker Desktop is a prerequisite"

**Solution:**
1. **Install Docker Desktop** if not installed: https://docs.docker.com/desktop/install/windows-install/
2. **Start Docker Desktop** application and wait for it to fully start
3. **Verify Docker is running:**
   ```powershell
   docker --version
   ```
4. **Try again:**
   ```powershell
   supabase start
   ```

### Issue: "Connection refused" even in local development

**Check:**
1. Is Python backend running? Check `http://localhost:8501/health`
2. Is Supabase local instance running? Check `supabase status`
3. Did you set the secret? Run: `supabase secrets set PYTHON_BACKEND_URL=http://localhost:8501`

### Issue: "localhost won't work" error

**Solution**: Make sure you're using **local Supabase** (`supabase start`), not Supabase Cloud. The code only allows localhost when `SUPABASE_URL` contains `localhost` or `127.0.0.1`.

### Issue: Don't want to install Docker?

**Alternative Option:** Use Supabase Cloud + ngrok for backend:
1. Use your Supabase Cloud project (not local)
2. Expose Python backend with ngrok: `ngrok http 8501`
3. Set Supabase secret: `supabase secrets set PYTHON_BACKEND_URL=https://your-ngrok-url.ngrok.io`
4. See `SUPABASE_BACKEND_SETUP.md` for details

**Note:** Local Supabase (with Docker) is recommended for full local development.

---

## 🌐 Production vs Local

| Environment | Backend URL | Setup |
|------------|-------------|-------|
| **Local** | `http://localhost:8501` | Just run `supabase start` and `python main.py` |
| **Production** | `https://your-public-url.com` | Need ngrok/cloudflare tunnel or deploy backend |

---

## 📚 Related Guides

- **Full Setup**: See `HOW_TO_RUN.md`
- **Environment Variables**: See `ENV_SETUP_GUIDE.md`
- **Production Setup**: See `SUPABASE_BACKEND_SETUP.md`

