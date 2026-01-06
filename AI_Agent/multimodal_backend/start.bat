@echo off
REM Start script for Multimodal AI Backend (Windows)

echo 🚀 Starting CtrlChecks Multimodal AI Backend...

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

REM Check for Ollama
where ollama >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  WARNING: Ollama not found in PATH!
    echo    Please install Ollama from: https://ollama.ai/download
    echo    Then download models: ollama pull qwen2.5:7b
)

REM Start server
echo ✅ Starting FastAPI server on http://localhost:8000
echo 📖 API docs available at http://localhost:8000/docs
echo.
python main.py

