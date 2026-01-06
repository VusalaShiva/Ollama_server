# 🔧 Module Import Errors - Quick Fixes

## ❌ Error: "No module named 'six'"

### Problem:
```
ModuleNotFoundError: No module named 'six'
```

This happens when torchvision tries to import but `six` package is missing.

### Quick Fix:

```powershell
# Install the missing module:
pip install six

# Then restart your server:
python main.py
```

**That's it!** Should work now.

---

## ❌ Error: "Could not import module 'BlipProcessor'"

### Problem:
```
ModuleNotFoundError: Could not import module 'BlipProcessor'
```

Usually caused by missing dependencies.

### Fix:

```powershell
# Install all required dependencies:
pip install six
pip install -r requirements.txt

# Reinstall transformers (if needed):
pip install --upgrade transformers

# Restart server:
python main.py
```

---

## 🔍 Common Missing Modules

### If you see "No module named 'X'":

```powershell
# Install common missing modules:
pip install six pillow numpy requests

# Or reinstall all requirements:
pip install -r requirements.txt --upgrade
```

---

## ✅ Complete Fix for Module Errors

```powershell
cd AI_Agent\multimodal_backend

# 1. Install missing dependencies:
pip install six

# 2. Reinstall all requirements:
pip install -r requirements.txt --upgrade

# 3. Install Ollama client:
pip install ollama requests

# 4. Try starting server again:
python main.py
```

---

## 🎯 Quick Reference

| Error | Fix |
|-------|-----|
| `No module named 'six'` | `pip install six` |
| `No module named 'pillow'` | `pip install pillow` |
| `No module named 'numpy'` | `pip install numpy` |
| `Could not import BlipProcessor` | `pip install six` then restart |

---

## ❌ Error: "cannot import name 'InterpolationMode'"

### Problem:
```
ImportError: cannot import name 'InterpolationMode' from 'torchvision.transforms'
```

This is a torchvision version compatibility issue.

### Quick Fix:

```powershell
# Upgrade torchvision to compatible version:
pip install --upgrade torchvision>=0.10.0

# OR reinstall with matching torch version:
pip uninstall torchvision
pip install torchvision --index-url https://download.pytorch.org/whl/cu121

# Then restart server:
python main.py
```

### Complete Fix (if above doesn't work):

```powershell
# Uninstall both:
pip uninstall torch torchvision

# Reinstall compatible versions:
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

# Verify versions match:
python -c "import torch; import torchvision; print(f'torch: {torch.__version__}, torchvision: {torchvision.__version__}')"

# Restart server:
python main.py
```

---

## 📝 Prevention

Make sure `requirements.txt` includes all dependencies:

```txt
six>=1.16.0
pillow>=10.0.0
numpy>=1.24.0
torchvision>=0.10.0
```

Then run:
```powershell
pip install -r requirements.txt
```

---

**Most module errors are fixed with: `pip install six` or `pip install --upgrade torchvision` 🎉**

