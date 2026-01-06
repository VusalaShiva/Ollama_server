# 🚀 Step 4A: ngrok Setup (Quick Testing)

## ⚡ Fastest Method - Perfect for Testing!

**Time:** ~10 minutes  
**Cost:** FREE (with limitations)

---

## 📋 What You'll Get

- Public HTTPS URL (secure)
- Works immediately
- No router configuration needed
- Perfect for testing and demos

---

## ✅ Step 4A.1: Sign Up for ngrok (2 minutes)

1. **Visit:** https://ngrok.com
2. **Click:** "Sign Up" (free account)
3. **Create account** (email + password)
4. **Login** to dashboard
5. **Get your auth token:**
   - Dashboard → "Your Authtoken"
   - Copy the token (you'll need it)

**✅ Checkpoint:** You have ngrok account and auth token!

---

## 📥 Step 4A.2: Install ngrok (2 minutes)

### Windows:
```powershell
# Option 1: Use winget
winget install ngrok

# Option 2: Manual download
# Visit: https://ngrok.com/download
# Download Windows version
# Extract and add to PATH (optional)
```

### Verify Installation:
```powershell
ngrok version
# Should show version number
```

**✅ Checkpoint:** `ngrok version` works!

---

## 🔑 Step 4A.3: Configure Auth Token (1 minute)

```powershell
# Replace YOUR_AUTH_TOKEN with your actual token:
ngrok config add-authtoken YOUR_AUTH_TOKEN

# Should show: "Authtoken saved to configuration file"
```

**✅ Checkpoint:** Token configured successfully!

---

## 🖥️ Step 4A.4: Start Your Server (1 minute)

```powershell
# In terminal 1, start your server:
cd AI_Agent\multimodal_backend
python main.py

# Server should be running on port 8501
# Keep this terminal open!
```

**✅ Checkpoint:** Server is running!

---

## 🌐 Step 4A.5: Create Tunnel (2 minutes)

**In a NEW terminal** (keep server running in first terminal):

```powershell
# Create tunnel to your server:
ngrok http 8501

# You'll see something like:
# Forwarding    https://abc123.ngrok.io -> http://localhost:8501
```

**Copy the HTTPS URL!** (e.g., `https://abc123.ngrok.io`)

**✅ Checkpoint:** You have a public ngrok URL!

---

## 🧪 Step 4A.6: Test Your Public URL (2 minutes)

### Test 1: Health Check
Open browser and visit:
```
https://YOUR_NGROK_URL.ngrok.io/health
```
Replace `YOUR_NGROK_URL` with your actual URL.

Should show your server's health status!

### Test 2: From Phone (Mobile Data)
- Turn off WiFi on your phone
- Use mobile data
- Visit: `https://YOUR_NGROK_URL.ngrok.io/health`
- Should work! ✅

**✅ Checkpoint:** Can access from external network!

---

## 📱 Step 4A.7: Update Your React App

```typescript
// In your React app, update API URL:
const API_BASE_URL = "https://YOUR_NGROK_URL.ngrok.io";

// Example:
const API_BASE_URL = "https://abc123.ngrok.io";

// Your app calls will now go through ngrok!
```

---

## ⚠️ Important Notes

### ngrok Limitations (Free Tier):
- ❌ URL changes each time you restart ngrok
- ❌ Limited requests per hour
- ❌ Need to keep ngrok running
- ❌ Not ideal for production

### For Production:
- Use paid ngrok plan ($8/month) for static URL
- Or switch to Port Forwarding / Dynamic DNS (see Steps 4B/4C)

---

## 🎯 Success Checklist

Before moving to security:
- [ ] ngrok account created
- [ ] ngrok installed
- [ ] Auth token configured
- [ ] Server running locally
- [ ] Tunnel created (public URL obtained)
- [ ] Can access from external network
- [ ] React app updated with ngrok URL

---

## 🆘 Troubleshooting

### "ngrok not found"
```powershell
# Make sure ngrok is installed:
winget install ngrok

# Or add ngrok to PATH manually
```

### "Authtoken invalid"
- ✅ Check token is correct (copy from dashboard)
- ✅ Make sure no extra spaces
- ✅ Try: `ngrok config add-authtoken YOUR_TOKEN` again

### "Address already in use"
- ✅ Stop other ngrok instances
- ✅ Check if port 8501 is available
- ✅ Restart terminal

### "Connection refused"
- ✅ Make sure your server is running (`python main.py`)
- ✅ Verify server is on port 8501
- ✅ Check ngrok is forwarding to correct port

---

## ✅ You're Ready!

Your server is now accessible worldwide via ngrok!

**⚠️ IMPORTANT:** Before sharing with users, enable security!

**→ Next Step: Go to `05-SECURITY_SETUP.md` (REQUIRED!)**

---

**Great! Your server is public! Now let's secure it! 🔒**

