# 🏠 Step 4C: Dynamic DNS Setup (Home-Friendly)

## ⚡ Works Even If IP Changes - Best for Home!

**Time:** ~25 minutes  
**Cost:** FREE

---

## 📋 What You'll Get

- Permanent hostname (easy to remember URL)
- Auto-updates when IP changes
- Works from home
- Free service

**Example URL:** `http://your-ai-server.ddns.net:8501`

---

## ✅ Step 4C.1: Choose DDNS Service (2 minutes)

Pick a free service:

### Option A: No-IP (Recommended)
- Website: https://www.noip.com
- Free hostnames: 3
- Easy Windows client

### Option B: DuckDNS
- Website: https://www.duckdns.org
- Free, simple
- Good for basic needs

### Option C: Dynu
- Website: https://www.dynu.com
- Free, feature-rich

**We'll use No-IP as example** (most user-friendly)

---

## 📝 Step 4C.2: Sign Up & Create Hostname (5 minutes)

### For No-IP:

1. **Visit:** https://www.noip.com
2. **Click:** "Sign Up" (free account)
3. **Create account:**
   - Email
   - Password
   - Choose username
4. **Verify email** (check inbox)
5. **Login** to dashboard
6. **Create hostname:**
   - Click "Dynamic DNS" → "Hostnames" → "Create Hostname"
   - Hostname: `your-ai-server` (choose your name)
   - Domain: `ddns.net` (or choose from list)
   - **Full hostname:** `your-ai-server.ddns.net`
   - IP Address: Leave blank (auto-updates)
7. **Save**

**✅ Checkpoint:** You have a hostname (e.g., `your-ai-server.ddns.net`)!

---

## 📥 Step 4C.3: Install DDNS Client (5 minutes)

### No-IP Windows Client:

1. **Download:** https://www.noip.com/download
2. **Install** the client
3. **Login** with your No-IP credentials
4. **Select hostname** to update
5. **Enable "Keep Alive"** or auto-update
6. **Start service** (runs in background)

### DuckDNS (Alternative):

```powershell
# DuckDNS uses web-based update (no client needed)
# Just visit: https://www.duckdns.org/update?domains=YOUR_DOMAIN&token=YOUR_TOKEN
```

**✅ Checkpoint:** DDNS client installed and running!

---

## 🔌 Step 4C.4: Setup Port Forwarding (10 minutes)

**Follow Step 4B (Port Forwarding) first:**
- See `04B-PORT_FORWARDING_SETUP.md`
- Setup port forwarding on router
- Configure firewall

**Or quick reminder:**

1. **Router login** → Port Forwarding section
2. **Add rule:**
   - External Port: 8501
   - Internal Port: 8501
   - Internal IP: [Your PC's local IP]
3. **Save**

**✅ Checkpoint:** Port forwarding configured!

---

## 🖥️ Step 4C.5: Start Your Server (1 minute)

```powershell
cd AI_Agent\multimodal_backend
python main.py

# Keep server running!
```

**✅ Checkpoint:** Server is running!

---

## 🧪 Step 4C.6: Test Dynamic DNS (2 minutes)

### Test 1: Check Hostname Resolves
```powershell
# Windows:
nslookup your-ai-server.ddns.net

# Should show your current public IP
```

### Test 2: Access via Hostname
Open browser:
```
http://your-ai-server.ddns.net:8501/health
```

Should show server status!

### Test 3: From External Network
- Use phone on mobile data
- Visit: `http://your-ai-server.ddns.net:8501/health`
- Should work! ✅

**✅ Checkpoint:** Hostname works!

---

## 📱 Step 4C.7: Update Your React App

```typescript
// In your React app:
const API_BASE_URL = "http://your-ai-server.ddns.net:8501";

// Example:
const API_BASE_URL = "http://my-ai-server.ddns.net:8501";
```

**Much better than IP address!** Easy to remember and share.

---

## ⚠️ Important Notes

### Auto-Updates:
- ✅ DDNS client automatically updates when IP changes
- ✅ No manual updates needed
- ✅ Works even if you restart router

### Keep Client Running:
- ✅ DDNS client must run in background
- ✅ Set to auto-start with Windows
- ✅ Keep it updated

### Free Service Limits:
- No-IP: Must confirm hostname every 30 days (free tier)
- DuckDNS: Completely free, no confirmation needed
- Dynu: Free, no confirmation needed

---

## 🎯 Success Checklist

Before moving to security:
- [ ] DDNS account created
- [ ] Hostname created
- [ ] DDNS client installed
- [ ] Client running and updating
- [ ] Port forwarding configured
- [ ] Server running
- [ ] Can access via hostname
- [ ] React app updated with hostname

---

## 🆘 Troubleshooting

### "Hostname doesn't resolve"
- ✅ Check DDNS client is running
- ✅ Verify hostname is correct
- ✅ Wait a few minutes (DNS propagation)
- ✅ Check client logs for errors

### "IP not updating"
- ✅ Verify DDNS client is logged in
- ✅ Check client settings
- ✅ Restart DDNS client
- ✅ Manually update from client

### "Can't access via hostname"
- ✅ Verify port forwarding works (test with IP first)
- ✅ Check hostname resolves: `nslookup your-hostname`
- ✅ Verify server is running
- ✅ Check firewall allows port 8501

### "No-IP hostname expired"
- ✅ Free tier requires confirmation every 30 days
- ✅ Login to No-IP and confirm hostname
- ✅ Or switch to DuckDNS (no confirmation needed)

---

## ✅ You're Ready!

Your server is now accessible via easy-to-remember hostname!

**⚠️ IMPORTANT:** Before sharing with users, enable security!

**→ Next Step: Go to `05-SECURITY_SETUP.md` (REQUIRED!)**

---

**Perfect! Your server has a friendly URL! Now secure it! 🔒**

