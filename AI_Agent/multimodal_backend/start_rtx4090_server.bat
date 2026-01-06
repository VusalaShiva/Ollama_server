@echo off
echo ========================================
echo   RTX 4090 AI Server - Startup Script
echo ========================================
echo.

REM Check if Ollama is running
echo [1/3] Checking Ollama...
ollama --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Ollama not found!
    echo Please install Ollama from: https://ollama.ai/download
    echo.
    echo Press any key to continue anyway...
    pause >nul
) else (
    echo [OK] Ollama is installed
)

REM Check GPU
echo [2/3] Checking GPU...
nvidia-smi >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] NVIDIA GPU not detected!
    echo Make sure NVIDIA drivers are installed.
    echo.
) else (
    echo [OK] GPU detected
    nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
)

REM Start server
echo.
echo [3/3] Starting AI Server...
echo Server will be available at: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

cd /d "%~dp0"
python main.py

pause

