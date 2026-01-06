# 🌐 Step 4B: Port Forwarding Setup (Permanent Access)

## ⚡ Free & Permanent - Best for Production!

**Time:** ~20 minutes  
**Cost:** FREE forever

---

## 📋 What You'll Get

- Permanent public access
- No third-party service needed
- Full control
- Production-ready

---

## ✅ Step 4B.1: Find Your Public IP (2 minutes)

```powershell
# Visit in browser:
https://whatismyipaddress.com

# Or:
https://www.whatismyip.com

# Note your public IP address (e.g., 123.45.67.89)
```

**Write it down!** You'll need it later.

**✅ Checkpoint:** You have your public IP address!

---

## 🖥️ Step 4B.2: Find Your Local IP (2 minutes)

```powershell
# Windows:
ipconfig

# Look for: IPv4 Address
# Example: 192.168.1.100

# Linux:
hostname -I
```

**Write it down!** You'll need it for port forwarding.

**✅ Checkpoint:** You have your local IP address!

---

## 🔧 Step 4B.3: Access Router Settings (2 minutes)

1. **Find router IP:**
   - Usually: `http://192.168.1.1` or `http://192.168.0.1`
   - Check router label/manual

2. **Open browser and go to router IP**

3. **Login:**
   - Username: Usually `admin` or blank
   - Password: Check router label/manual
   - If changed: Use your custom credentials

**✅ Checkpoint:** You're logged into router!

---

## 🔌 Step 4B.4: Setup Port Forwarding (5 minutes)

### Find Port Forwarding Section:
Look for:
- "Port Forwarding"
- "Virtual Server"
- "Applications & Gaming"
- "NAT Forwarding"

### Add Port Forwarding Rule:

**Fill in these details:**

```
Service Name: AI Server
External Port: 8501
Internal Port: 8501
Internal IP: [Your Local IP]  (e.g., 192.168.1.100)
Protocol: TCP
Status: Enabled
```

**Example:**
```
Service Name: AI Server
External Port: 8501
Internal Port: 8501
Internal IP: 192.168.1.100
Protocol: TCP
```

### Save and Apply

**✅ Checkpoint:** Port forwarding rule added!

---

## 🔥 Step 4B.5: Configure Firewall (2 minutes)

### Windows Firewall:
```powershell
# Allow port 8501:
netsh advfirewall firewall add rule name="AI Server" dir=in action=allow protocol=TCP localport=8501

# Verify rule added:
netsh advfirewall firewall show rule name="AI Server"
```

### Linux Firewall (ufw):
```bash
sudo ufw allow 8501/tcp
sudo ufw status
```

**✅ Checkpoint:** Firewall allows port 8501!

---

## 🖥️ Step 4B.6: Start Your Server (1 minute)

```powershell
cd AI_Agent\multimodal_backend
python main.py

# Keep server running!
```

**✅ Checkpoint:** Server is running!

---

## 🧪 Step 4B.7: Test Public Access (5 minutes)

### Test 1: From External Network
1. **Use phone on mobile data** (not WiFi)
2. **Visit:** `http://YOUR_PUBLIC_IP:8501/health`
   - Replace `YOUR_PUBLIC_IP` with your actual public IP
3. **Should work!** ✅

### Test 2: Health Check
```
http://YOUR_PUBLIC_IP:8501/health
```

Should show server status!

### Test 3: Test from Different Location
- Ask friend to test
- Or use VPN to different location
- Visit: `http://YOUR_PUBLIC_IP:8501/health`

**✅ Checkpoint:** Can access from external network!

---

## 📱 Step 4B.8: Update Your React App

```typescript
// In your React app:
const API_BASE_URL = "http://YOUR_PUBLIC_IP:8501";

// Example:
const API_BASE_URL = "http://123.45.67.89:8501";
```

**Note:** Using IP address. For better URL, see Dynamic DNS (Step 4C).

---

## ⚠️ Important Notes

### IP Address Changes:
- ❌ If your public IP changes, you'll need to update
- ✅ Use Dynamic DNS (Step 4C) to avoid this

### Security:
- ⚠️ **Must enable security!** (See Step 5)
- ⚠️ No HTTPS by default (consider adding)

### Router Restart:
- ✅ Port forwarding persists after router restart
- ✅ Check if rule still exists after restart

---

## 🎯 Success Checklist

Before moving to security:
- [ ] Public IP found
- [ ] Local IP found
- [ ] Router accessed
- [ ] Port forwarding rule added
- [ ] Firewall configured
- [ ] Server running
- [ ] Can access from external network
- [ ] React app updated with public IP

---

## 🆘 Troubleshooting

### "Can't access router"
- ✅ Check router IP (try 192.168.1.1, 192.168.0.1, 10.0.0.1)
- ✅ Check router manual for default IP
- ✅ Try reset router (last resort)

### "Can't login to router"
- ✅ Check default credentials on router label
- ✅ Try: admin/admin, admin/password, admin/(blank)
- ✅ Contact ISP if router was provided by them

### "Port forwarding not working"
- ✅ Verify internal IP is correct
- ✅ Check port numbers match (8501)
- ✅ Restart router after adding rule
- ✅ Verify server is running

### "Still can't access from outside"
- ✅ Check firewall allows port 8501
- ✅ Verify router port forwarding is enabled
- ✅ Some ISPs block incoming connections (check with ISP)
- ✅ Test with phone on mobile data (not WiFi)

### "IP address changed"
- ✅ Use Dynamic DNS (Step 4C) for auto-update
- ✅ Or manually update React app with new IP

---

## ✅ You're Ready!

Your server is now permanently accessible worldwide!

**⚠️ IMPORTANT:** Before sharing with users, enable security!

**→ Next Step: Go to `05-SECURITY_SETUP.md` (REQUIRED!)**

---

**Excellent! Your server is public and permanent! Now secure it! 🔒**

