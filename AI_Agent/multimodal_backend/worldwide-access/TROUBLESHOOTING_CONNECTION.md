# 🔧 Connection Troubleshooting

## ❌ Error: "ERR_ADDRESS_INVALID" or "This site can't be reached"

### Problem:
Trying to access `http://0.0.0.0:8501/health` in browser and getting error.

### Solution: Use `localhost` Instead!

**❌ Wrong:**
```
http://0.0.0.0:8501/health
```

**✅ Correct:**
```
http://localhost:8501/health
```

---

## 🎯 Why This Happens

When you see:
```
INFO:     Uvicorn running on http://0.0.0.0:8501
```

**`0.0.0.0` is a bind address** - it means "listen on all network interfaces"
- ✅ Server is listening correctly
- ❌ But you can't use `0.0.0.0` in a browser
- ✅ Use `localhost` or `127.0.0.1` instead

---

## ✅ Correct URLs to Use

### In Browser:
- ✅ `http://localhost:8501/health`
- ✅ `http://127.0.0.1:8501/health`
- ❌ `http://0.0.0.0:8501/health` (won't work)

### In Command Line (curl):
- ✅ `curl http://localhost:8501/health`
- ✅ `curl http://127.0.0.1:8501/health`
- ❌ `curl http://0.0.0.0:8501/health` (won't work)

---

## 🧪 Quick Test

```powershell
# Test 1: Browser
# Open: http://localhost:8501/health

# Test 2: Command line
curl http://localhost:8501/health

# Test 3: PowerShell
Invoke-WebRequest -Uri http://localhost:8501/health
```

---

## 📋 All Endpoints (Use localhost)

- Health: `http://localhost:8501/health`
- Root: `http://localhost:8501/`
- Models: `http://localhost:8501/models`
- Chat: `http://localhost:8501/chat` (POST)

---

## ✅ Summary

**Server shows:** `http://0.0.0.0:8501` ✅ (this is correct for server)
**You use:** `http://localhost:8501` ✅ (this is correct for you)

**Both are the same server, just different addresses!** 🎉

