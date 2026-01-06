# 📖 Quick Reference Guide

## 🚀 Quick Commands

### Start Server:
```powershell
cd AI_Agent\multimodal_backend
python main.py
```

### Check Health:
```powershell
curl http://localhost:8501/health
```

### Test Chat:
```powershell
curl -X POST http://localhost:8501/chat ^
  -H "Content-Type: application/json" ^
  -H "X-API-Key: your-key" ^
  -d "{\"prompt\":\"Hello\",\"model\":\"qwen2.5:7b\"}"
```

### Check GPU:
```powershell
nvidia-smi
```

### List Models:
```powershell
ollama list
```

---

## 🔗 Quick Links

### Your Server URLs:
- **Local:** `http://localhost:8501`
- **Public:** `http://YOUR_PUBLIC_URL:8501`

### Endpoints:
- Health: `GET /health`
- Chat: `POST /chat`
- Models: `GET /models`
- Root: `GET /`

---

## 🔑 API Key Format

```typescript
headers: {
  'X-API-Key': 'your-api-key-here'
}
```

---

## 📋 Common Tasks

### Restart Server:
1. Stop: `Ctrl+C`
2. Start: `python main.py`

### Check Logs:
- View console output
- Check for errors

### Update Models:
```powershell
ollama pull qwen2.5:7b
```

### Generate API Key:
```python
import secrets
print(secrets.token_urlsafe(32))
```

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Server won't start | Check port 8501 is free |
| Invalid API key | Verify key matches server config |
| Connection refused | Check server is running |
| Rate limit exceeded | Wait 60 seconds |
| Model not found | Run `ollama pull model-name` |

---

## 📞 Support

- Check guide: `README.md`
- Troubleshooting: `07-TESTING_TROUBLESHOOTING.md`
- Full docs: See numbered guides

---

**Quick reference for daily use! 📚**

