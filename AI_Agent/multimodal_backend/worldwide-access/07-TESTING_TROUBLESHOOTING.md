# 🧪 Step 7: Testing & Troubleshooting

## ✅ Verify Everything Works!

**Time:** ~15 minutes

---

## 🎯 Testing Checklist

Run through these tests to verify your setup:

- [ ] Server runs locally
- [ ] Server accessible via public URL
- [ ] Security works (API keys required)
- [ ] React app connects to server
- [ ] Can access from different networks
- [ ] Can access from different devices
- [ ] Can access from different countries (if possible)

---

## 🧪 Test 1: Local Server (2 minutes)

### Test Server Health:
```powershell
# Should return server status:
curl http://localhost:8501/health

# Or visit in browser:
http://localhost:8501/health
```

**Expected:** JSON with `"status": "healthy"`

### Test Chat Endpoint:
```powershell
curl -X POST http://localhost:8501/chat ^
  -H "Content-Type: application/json" ^
  -H "X-API-Key: your-api-key" ^
  -d "{\"prompt\":\"Hello!\",\"model\":\"qwen2.5:7b\"}"
```

**Expected:** AI response

**✅ If passes:** Server is working locally!

---

## 🌐 Test 2: Public Access (3 minutes)

### From Same Network:
1. Find your local IP: `ipconfig`
2. On phone (same WiFi): Visit `http://YOUR_LOCAL_IP:8501/health`
3. Should work!

### From External Network:
1. Turn off WiFi on phone
2. Use mobile data
3. Visit your public URL: `http://YOUR_PUBLIC_URL:8501/health`
4. Should work!

**✅ If passes:** Public access is working!

---

## 🔒 Test 3: Security (2 minutes)

### Test Without API Key (Should Fail):
```powershell
curl -X POST http://YOUR_PUBLIC_URL:8501/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"prompt\":\"Hello\"}"
```

**Expected:** `401 Unauthorized`

### Test With Wrong API Key (Should Fail):
```powershell
curl -X POST http://YOUR_PUBLIC_URL:8501/chat ^
  -H "Content-Type: application/json" ^
  -H "X-API-Key: wrong-key" ^
  -d "{\"prompt\":\"Hello\"}"
```

**Expected:** `401 Unauthorized`

### Test With Correct API Key (Should Work):
```powershell
curl -X POST http://YOUR_PUBLIC_URL:8501/chat ^
  -H "Content-Type: application/json" ^
  -H "X-API-Key: your-correct-key" ^
  -d "{\"prompt\":\"Hello\",\"model\":\"qwen2.5:7b\"}"
```

**Expected:** AI response

**✅ If passes:** Security is working!

---

## 📱 Test 4: React App (3 minutes)

1. **Start your React app:**
   ```powershell
   npm run dev
   ```

2. **Test chat feature:**
   - Send a message
   - Should get AI response
   - Check console for errors

3. **Test from different device:**
   - Use phone browser
   - Visit your app URL
   - Test chat feature

**✅ If passes:** App integration works!

---

## 🌍 Test 5: Worldwide Access (5 minutes)

### From Different Country (If Possible):
- Ask friend in different country to test
- Or use VPN to different location
- Visit your public URL
- Test chat endpoint

### Expected Response Time:
- Same country: 2-3 seconds
- Different continent: 2-5 seconds
- Should work, just slightly slower

**✅ If passes:** Worldwide access confirmed!

---

## 🆘 Common Issues & Solutions

### Issue 1: "Connection Refused"

**Symptoms:**
- Can't connect to server
- "Connection refused" error

**Solutions:**
1. ✅ Check server is running: `python main.py`
2. ✅ Verify port 8501 is open
3. ✅ Check firewall allows port 8501
4. ✅ Verify URL is correct
5. ✅ Test with `localhost` first

---

### Issue 2: "Invalid API Key"

**Symptoms:**
- 401 Unauthorized error
- "Invalid API key" message

**Solutions:**
1. ✅ Verify API key matches server configuration
2. ✅ Check header name: `X-API-Key` (case-sensitive)
3. ✅ Ensure no extra spaces in key
4. ✅ Restart server after changing keys
5. ✅ Check environment variables are loaded

---

### Issue 3: "Rate Limit Exceeded"

**Symptoms:**
- 429 Too Many Requests
- "Rate limit exceeded" message

**Solutions:**
1. ✅ Wait 60 seconds
2. ✅ Reduce request frequency
3. ✅ Check rate limit settings (default: 10/min)
4. ✅ Increase limit if legitimate use

---

### Issue 4: "Hostname Not Found"

**Symptoms:**
- Can't resolve hostname
- DNS error

**Solutions:**
1. ✅ Check DDNS client is running
2. ✅ Verify hostname is correct
3. ✅ Wait a few minutes (DNS propagation)
4. ✅ Check DDNS service status
5. ✅ Try using IP address instead

---

### Issue 5: "Port Forwarding Not Working"

**Symptoms:**
- Can access locally, not externally
- External requests timeout

**Solutions:**
1. ✅ Verify port forwarding rule in router
2. ✅ Check internal IP is correct
3. ✅ Restart router after adding rule
4. ✅ Check ISP doesn't block incoming connections
5. ✅ Test with different external network

---

### Issue 6: "Slow Response Times"

**Symptoms:**
- Takes 10+ seconds to respond
- Server seems slow

**Solutions:**
1. ✅ Check GPU usage: `nvidia-smi`
2. ✅ Monitor CPU usage
3. ✅ Check network connection
4. ✅ Verify models are loaded
5. ✅ Restart server if needed

---

### Issue 7: "CORS Errors"

**Symptoms:**
- Browser CORS errors
- Requests blocked

**Solutions:**
1. ✅ Server already has CORS enabled
2. ✅ Check server is accessible
3. ✅ Verify URL format (http:// or https://)
4. ✅ Check browser console for details

---

### Issue 8: "Model Not Available"

**Symptoms:**
- 500 error
- "Model not found"

**Solutions:**
1. ✅ Check: `ollama list`
2. ✅ Verify model name is correct
3. ✅ Pull missing model: `ollama pull model-name`
4. ✅ Check server logs for details

---

## 🔍 Debugging Tips

### Check Server Logs:
```powershell
# Watch server logs in real-time
# Look for errors, warnings
```

### Check GPU Usage:
```powershell
nvidia-smi
# Should show GPU activity when processing
```

### Test Individual Components:
```powershell
# Test Ollama directly:
ollama run qwen2.5:7b "Hello"

# Test server health:
curl http://localhost:8501/health

# Test with curl:
curl -X POST http://localhost:8501/chat ...
```

### Network Testing:
```powershell
# Check if port is open:
telnet YOUR_PUBLIC_IP 8501

# Check DNS resolution:
nslookup your-hostname.ddns.net
```

---

## ✅ Final Verification

Run this complete test:

```powershell
# 1. Local health check
curl http://localhost:8501/health

# 2. Public health check
curl http://YOUR_PUBLIC_URL:8501/health

# 3. Security test (should fail)
curl -X POST http://YOUR_PUBLIC_URL:8501/chat -d "{}"

# 4. Valid request (should work)
curl -X POST http://YOUR_PUBLIC_URL:8501/chat \
  -H "X-API-Key: your-key" \
  -H "Content-Type: application/json" \
  -d "{\"prompt\":\"Test\",\"model\":\"qwen2.5:7b\"}"
```

All should return expected results!

---

## 📊 Performance Benchmarks

### Expected Response Times:
- **Local network:** 2-3 seconds
- **Same country:** 2-4 seconds
- **Different continent:** 3-5 seconds
- **With GPU:** Faster responses

### Capacity:
- **Concurrent users:** 50-100
- **Daily users:** 200-300
- **Requests per minute:** 10 per IP (default)

---

## 🎉 Success!

If all tests pass, your server is:
- ✅ Running correctly
- ✅ Accessible worldwide
- ✅ Secure (API keys working)
- ✅ Integrated with your app
- ✅ Ready for users!

**→ Next Step: Go to `08-MONITORING.md` to keep it running smoothly!**

---

**Excellent work! Everything is tested and working! 🎊**

