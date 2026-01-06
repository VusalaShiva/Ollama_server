# 📊 Step 8: Monitoring & Maintenance

## 🎯 Keep Your Server Running Smoothly

**Time:** ~10 minutes setup, ongoing monitoring

---

## 🎯 Why Monitor?

Monitoring helps you:
- ✅ Catch issues early
- ✅ Track usage
- ✅ Optimize performance
- ✅ Ensure uptime
- ✅ Manage resources

---

## 📊 Step 8.1: Monitor Server Health (2 minutes)

### Check Server Status:

**Health Endpoint:**
```powershell
# Visit in browser:
http://YOUR_SERVER_URL:8501/health

# Or use curl:
curl http://YOUR_SERVER_URL:8501/health
```

**What to check:**
- ✅ Status: "healthy"
- ✅ GPU: available
- ✅ Ollama: models loaded
- ✅ Models: list of available models

---

## 🖥️ Step 8.2: Monitor GPU Usage (2 minutes)

### Check GPU Status:

```powershell
# Real-time GPU monitoring:
nvidia-smi

# Continuous monitoring (updates every 2 seconds):
watch -n 2 nvidia-smi

# Windows PowerShell (if watch not available):
# Just run nvidia-smi repeatedly
```

**What to watch:**
- ✅ GPU utilization (should be high when processing)
- ✅ Memory usage (VRAM usage)
- ✅ Temperature (should be reasonable)
- ✅ Power usage

---

## 📈 Step 8.3: Monitor Server Logs (2 minutes)

### View Logs:

**Server logs show:**
- Requests received
- Processing times
- Errors/warnings
- API key usage
- Rate limit violations

**Watch logs in real-time:**
```powershell
# If using systemd (Linux):
journalctl -u your-service -f

# Or check console output if running manually
```

**What to look for:**
- ❌ Error messages
- ❌ Repeated failures
- ❌ Slow response times
- ❌ Unusual patterns

---

## 🔄 Step 8.4: Monitor Resource Usage (2 minutes)

### Check System Resources:

**CPU Usage:**
```powershell
# Windows:
tasklist
# Or use Task Manager

# Linux:
top
# Or: htop
```

**Memory Usage:**
```powershell
# Windows:
systeminfo | findstr "Total Physical Memory"

# Linux:
free -h
```

**Disk Space:**
```powershell
# Windows:
wmic logicaldisk get size,freespace,caption

# Linux:
df -h
```

**What to watch:**
- ✅ CPU usage (should be reasonable)
- ✅ Memory usage (shouldn't be maxed out)
- ✅ Disk space (models take space)

---

## 📊 Step 8.5: Track Usage (2 minutes)

### Monitor API Usage:

**Check rate limit status:**
- Look at server logs
- Track request counts
- Monitor per-IP usage

**Simple usage counter:**
```python
# Add to main.py for basic tracking:
request_count = 0

@app.middleware("http")
async def count_requests(request, call_next):
    global request_count
    request_count += 1
    logger.info(f"Request #{request_count}")
    return await call_next(request)
```

### Monitor Model Usage:
- Which models are used most?
- Response times per model
- Success rates

---

## 🚨 Step 8.6: Set Up Alerts (Optional)

### Simple Alert System:

**Check server periodically:**
```powershell
# Create script: check-server.ps1
$response = Invoke-WebRequest -Uri "http://localhost:8501/health"
if ($response.StatusCode -ne 200) {
    Write-Host "ALERT: Server down!"
    # Add notification here (email, etc.)
}
```

**Run as scheduled task:**
- Windows: Task Scheduler
- Linux: Cron job
- Check every 5 minutes

---

## 🔧 Daily Maintenance (5 minutes)

### Daily Tasks:

1. **Check server status:**
   ```powershell
   curl http://localhost:8501/health
   ```

2. **Check GPU:**
   ```powershell
   nvidia-smi
   ```

3. **Review logs:**
   - Look for errors
   - Check for warnings

4. **Verify access:**
   - Test from external network
   - Ensure users can access

---

## 📅 Weekly Maintenance (15 minutes)

### Weekly Tasks:

1. **Update software:**
   ```powershell
   # Update Python packages:
   pip install --upgrade -r requirements.txt
   
   # Update Ollama:
   ollama pull qwen2.5:7b  # Re-pull models (updates)
   ```

2. **Review usage:**
   - Check request counts
   - Review error logs
   - Analyze performance

3. **Check disk space:**
   - Models take space
   - Clean up if needed

4. **Backup configuration:**
   - Save API keys securely
   - Backup server config

---

## 🔄 Monthly Maintenance (30 minutes)

### Monthly Tasks:

1. **Rotate API keys:**
   - Generate new keys
   - Update server
   - Update app
   - Revoke old keys

2. **Review security:**
   - Check for vulnerabilities
   - Update dependencies
   - Review access logs

3. **Performance optimization:**
   - Analyze response times
   - Optimize if needed
   - Consider caching

4. **Resource planning:**
   - Review usage trends
   - Plan for growth
   - Optimize costs

---

## 🎯 Key Metrics to Track

### Server Metrics:
- ✅ Uptime percentage
- ✅ Response times
- ✅ Error rates
- ✅ Request counts

### Resource Metrics:
- ✅ GPU utilization
- ✅ CPU usage
- ✅ Memory usage
- ✅ Disk space

### Usage Metrics:
- ✅ Users per day
- ✅ Requests per hour
- ✅ Model usage
- ✅ Geographic distribution

---

## 🛠️ Quick Fixes

### Server Not Responding:
```powershell
# Restart server:
# Stop current instance (Ctrl+C)
python main.py

# Or if running as service:
systemctl restart your-service
```

### GPU Overloaded:
```powershell
# Check what's using GPU:
nvidia-smi

# Restart server to clear GPU memory
```

### High Memory Usage:
```powershell
# Restart server
# Or reduce number of loaded models
```

---

## 📱 Quick Status Dashboard (Optional)

### Create Simple Status Page:

```html
<!-- status.html -->
<!DOCTYPE html>
<html>
<head>
    <title>Server Status</title>
    <meta http-equiv="refresh" content="30">
</head>
<body>
    <h1>AI Server Status</h1>
    <div id="status">Loading...</div>
    <script>
        fetch('http://YOUR_SERVER:8501/health')
            .then(r => r.json())
            .then(data => {
                document.getElementById('status').innerHTML = 
                    JSON.stringify(data, null, 2);
            });
    </script>
</body>
</html>
```

---

## ✅ Monitoring Checklist

Set up monitoring:
- [ ] Health check endpoint working
- [ ] GPU monitoring setup
- [ ] Log viewing configured
- [ ] Resource monitoring active
- [ ] Usage tracking enabled
- [ ] Alerts configured (optional)
- [ ] Daily maintenance routine
- [ ] Weekly maintenance schedule

---

## 🎉 You're All Set!

Your server is monitored and maintained!

**Regular monitoring ensures:**
- ✅ High uptime
- ✅ Good performance
- ✅ Happy users
- ✅ Early problem detection

---

## 📚 Additional Resources

- **Server logs:** Check regularly
- **GPU monitoring:** `nvidia-smi`
- **Network monitoring:** Router admin panel
- **Usage analytics:** Server logs analysis

---

**Congratulations! Your worldwide AI server is complete and monitored! 🎊**

**Everything is set up and ready for users worldwide! 🌍✨**

