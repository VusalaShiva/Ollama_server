# 🏠 Dynamic DNS Setup - For Your Flow Genius AI App

## 📋 Overview

This guide will help you set up Dynamic DNS so your React app can access your backend server from anywhere, even when your home IP address changes.

**Your Current Setup:**
- Backend: FastAPI server on `localhost:8501`
- Frontend: React app using `VITE_PYTHON_BACKEND_URL` and `VITE_API_BASE_URL`
- Components: ImageProcessing, TextProcessing, AudioProcessing all connect to backend

**After Setup:**
- Backend accessible via: `http://your-ai-server.ddns.net:8501`
- Frontend automatically uses the new URL
- Works even when your IP changes!

---

## ✅ Step 1: Choose & Sign Up for DDNS Service (5 minutes)

### Option A: No-IP (Recommended - Easiest)

1. **Visit:** https://www.noip.com
2. **Click:** "Sign Up" (free account)
3. **Create account:**
   - Email
   - Password
   - Username
4. **Verify email** (check inbox)
5. **Login** to dashboard

### Option B: DuckDNS (Alternative - No Confirmation Needed)

1. **Visit:** https://www.duckdns.org
2. **Sign in with:** Google, Twitter, or Reddit
3. **Create domain:** Choose a subdomain (e.g., `my-ai-server`)
4. **Get token:** Copy your token (you'll need it)

**We'll use No-IP as example** (most user-friendly)

---

## 📝 Step 2: Create Hostname (3 minutes)

### For No-IP:

1. **Login** to No-IP dashboard
2. **Click:** "Dynamic DNS" → "Hostnames" → "Create Hostname"
3. **Fill in:**
   - Hostname: `your-ai-server` (choose your own name)
   - Domain: `ddns.net` (or choose from list)
   - **Full hostname:** `your-ai-server.ddns.net`
   - IP Address: Leave blank (auto-updates)
4. **Click:** "Create Hostname"

**✅ Checkpoint:** You have a hostname! (e.g., `your-ai-server.ddns.net`)

**Write it down!** You'll need it for configuration.

---

## 📥 Step 3: Install DDNS Client (5 minutes)

### No-IP Windows Client:

1. **Download:** https://www.noip.com/download
2. **Install** the client
3. **Login** with your No-IP credentials
4. **Select hostname** to update (the one you just created)
5. **Enable "Keep Alive"** or auto-update
6. **Start service** (runs in background)

**✅ Checkpoint:** DDNS client is running and updating your IP!

### DuckDNS (Alternative - No Client Needed):

DuckDNS uses web-based updates. You can set up a scheduled task or use a simple script.

---

## 🔌 Step 4: Setup Port Forwarding (10 minutes)

**IMPORTANT:** You must complete port forwarding before Dynamic DNS will work!

### Quick Steps:

1. **Find your router's IP:**
   ```powershell
   ipconfig
   # Look for "Default Gateway" (e.g., 192.168.1.1)
   ```

2. **Login to router:**
   - Open browser: `http://192.168.1.1` (or your gateway IP)
   - Login with admin credentials

3. **Find Port Forwarding section:**
   - Usually under: "Advanced" → "Port Forwarding" or "NAT"
   - Different routers have different names

4. **Add port forwarding rule:**
   - **Service Name:** AI Backend (or any name)
   - **External Port:** 8501
   - **Internal Port:** 8501
   - **Protocol:** TCP (or Both)
   - **Internal IP:** Your PC's local IP (from `ipconfig`)
   - **Enable:** Yes

5. **Save** and restart router if needed

**✅ Checkpoint:** Port forwarding configured!

**For detailed instructions, see:** `04B-PORT_FORWARDING_SETUP.md`

---

## 🖥️ Step 5: Start Your Backend Server (1 minute)

```powershell
# Navigate to backend:
cd AI_Agent\multimodal_backend

# Start server:
python main.py

# You should see:
# INFO:     Uvicorn running on http://0.0.0.0:8501
```

**Keep this terminal open!** Server must keep running.

**✅ Checkpoint:** Server is running!

---

## 🧪 Step 6: Test Dynamic DNS (3 minutes)

### Test 1: Check Hostname Resolves

```powershell
# Windows PowerShell:
nslookup your-ai-server.ddns.net

# Should show your current public IP
```

### Test 2: Test from Browser

Open browser and visit:
```
http://your-ai-server.ddns.net:8501/health
```

**Should show:** Server health status with GPU and model information!

### Test 3: Test from External Network

- Use your phone on mobile data (not WiFi)
- Visit: `http://your-ai-server.ddns.net:8501/health`
- Should work! ✅

**✅ Checkpoint:** Hostname works from outside your network!

---

## 📱 Step 7: Update Your React App Configuration

Now update your app to use the Dynamic DNS hostname!

### Option A: Use Environment Variables (Recommended)

Create or update `.env` file in your project root:

```env
# .env file (in project root)

# For local development (when testing locally):
# VITE_PYTHON_BACKEND_URL=http://localhost:8501
# VITE_API_BASE_URL=http://localhost:8501

# For production (after DDNS setup):
VITE_PYTHON_BACKEND_URL=http://your-ai-server.ddns.net:8501
VITE_API_BASE_URL=http://your-ai-server.ddns.net:8501

# API Key (if you enable security later):
# VITE_API_KEY=your-api-key-here
```

**Replace `your-ai-server.ddns.net` with YOUR actual hostname!**

### Option B: Update Config Files Directly

If you prefer to hardcode (not recommended), update these files:

**File: `src/lib/api-config.ts`**
```typescript
export const API_CONFIG = {
  BASE_URL: import.meta.env.VITE_API_BASE_URL || "http://your-ai-server.ddns.net:8501",
  API_KEY: import.meta.env.VITE_API_KEY || "",
};
```

**Files that use `PYTHON_BACKEND_URL`:**
- `src/components/multimodal/ImageProcessing.tsx`
- `src/components/multimodal/TextProcessing.tsx`
- `src/components/multimodal/AudioProcessing.tsx`
- `src/lib/prompt-analyzer.ts`

Update the default value in each:
```typescript
const PYTHON_BACKEND_URL = import.meta.env.VITE_PYTHON_BACKEND_URL || 'http://your-ai-server.ddns.net:8501';
```

**✅ Checkpoint:** App configuration updated!

---

## 🔄 Step 8: Restart Your React App

After updating environment variables:

```powershell
# Stop the current dev server (Ctrl+C)
# Then restart:
npm run dev
```

**The app will now use your Dynamic DNS hostname!**

---

## 🧪 Step 9: Test Your App

1. **Open your React app:** `http://localhost:5173` (or your dev port)
2. **Go to:** Multimodal Builder → Image Processing
3. **Upload an image** and process it
4. **Check browser console:** Should show requests to `your-ai-server.ddns.net:8501`
5. **Should work!** ✅

**Test from external device:**
- Deploy your React app (or use ngrok for testing)
- Access from phone/another computer
- Should connect to your backend via DDNS!

---

## ⚠️ Important Notes

### Auto-Updates:
- ✅ DDNS client automatically updates when IP changes
- ✅ No manual updates needed
- ✅ Works even if you restart router

### Keep Client Running:
- ✅ DDNS client must run in background
- ✅ Set to auto-start with Windows (in client settings)
- ✅ Keep it updated

### Free Service Limits:
- **No-IP:** Must confirm hostname every 30 days (free tier)
  - Login to No-IP dashboard and click "Confirm" when prompted
- **DuckDNS:** Completely free, no confirmation needed
- **Dynu:** Free, no confirmation needed

### Development vs Production:
- **Local development:** App will use `localhost:8501` (if `VITE_API_BASE_URL` not set)
- **Production:** App will use your DDNS hostname
- **Override:** Set environment variables to force specific URL

---

## 🎯 Success Checklist

Before moving to security:
- [ ] DDNS account created
- [ ] Hostname created (e.g., `your-ai-server.ddns.net`)
- [ ] DDNS client installed and running
- [ ] Client updating IP automatically
- [ ] Port forwarding configured (port 8501)
- [ ] Backend server running (`python main.py`)
- [ ] Can access via hostname: `http://your-ai-server.ddns.net:8501/health`
- [ ] `.env` file updated with hostname
- [ ] React app restarted
- [ ] App connects to backend via DDNS
- [ ] Tested from external network

---

## 🆘 Troubleshooting

### "Hostname doesn't resolve"

**Check:**
- ✅ DDNS client is running
- ✅ Verify hostname is correct
- ✅ Wait a few minutes (DNS propagation takes time)
- ✅ Check client logs for errors
- ✅ Try: `nslookup your-ai-server.ddns.net`

### "IP not updating"

**Check:**
- ✅ DDNS client is logged in
- ✅ Check client settings
- ✅ Restart DDNS client
- ✅ Manually update from client
- ✅ Check internet connection

### "Can't access via hostname"

**Check:**
- ✅ Port forwarding works (test with IP first: `http://YOUR_PUBLIC_IP:8501/health`)
- ✅ Hostname resolves: `nslookup your-hostname`
- ✅ Server is running: `python main.py`
- ✅ Firewall allows port 8501
- ✅ Router port forwarding is enabled

### "React app can't connect"

**Check:**
- ✅ `.env` file has correct hostname
- ✅ Restarted React app after updating `.env`
- ✅ Check browser console for errors
- ✅ Verify hostname is accessible: `http://your-ai-server.ddns.net:8501/health`
- ✅ Check CORS settings in backend (should allow your frontend origin)

### "No-IP hostname expired"

**Solution:**
- ✅ Free tier requires confirmation every 30 days
- ✅ Login to No-IP dashboard
- ✅ Click "Confirm" on your hostname
- ✅ Or switch to DuckDNS (no confirmation needed)

### "Connection refused from React app"

**Check:**
- ✅ Backend server is running
- ✅ Port forwarding is correct
- ✅ Firewall allows port 8501
- ✅ Test directly: `http://your-ai-server.ddns.net:8501/health`
- ✅ Check if using `http://` not `https://` (unless you set up SSL)

---

## 🔒 Next Steps: Security (IMPORTANT!)

**⚠️ WARNING:** Your server is now accessible from the internet!

Before sharing with users, you MUST enable security:

**→ Next Step: Go to `05-SECURITY_SETUP.md` (REQUIRED!)**

This will add:
- API key authentication
- Rate limiting
- Request validation

---

## 📝 Quick Reference

### Your Configuration:

**Hostname:** `your-ai-server.ddns.net` (replace with yours)

**Backend URL:** `http://your-ai-server.ddns.net:8501`

**Environment Variables:**
```env
VITE_PYTHON_BACKEND_URL=http://your-ai-server.ddns.net:8501
VITE_API_BASE_URL=http://your-ai-server.ddns.net:8501
```

**Test URL:** `http://your-ai-server.ddns.net:8501/health`

---

## ✅ You're Ready!

Your server is now accessible via easy-to-remember hostname!

**Your app can now:**
- ✅ Connect to backend from anywhere
- ✅ Work even when IP changes
- ✅ Share with users (after security setup)

**⚠️ IMPORTANT:** Enable security before sharing! 🔒

**→ Next: `05-SECURITY_SETUP.md`**

---

**Perfect! Your server has a friendly URL! Now secure it! 🔒**

