#!/bin/bash

echo "========================================"
echo "  RTX 4090 AI Server - Startup Script"
echo "========================================"
echo ""

# Check if Ollama is running
echo "[1/3] Checking Ollama..."
if command -v ollama &> /dev/null; then
    echo "[OK] Ollama is installed"
    ollama --version
else
    echo "[WARNING] Ollama not found!"
    echo "Please install Ollama from: https://ollama.ai/download"
    echo ""
    read -p "Press enter to continue anyway..."
fi

# Check GPU
echo ""
echo "[2/3] Checking GPU..."
if command -v nvidia-smi &> /dev/null; then
    if nvidia-smi &> /dev/null; then
        echo "[OK] GPU detected"
        nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
    else
        echo "[WARNING] NVIDIA GPU not detected!"
    fi
else
    echo "[WARNING] nvidia-smi not found!"
fi

# Start server
echo ""
echo "[3/3] Starting AI Server..."
echo "Server will be available at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd "$(dirname "$0")"
python3 main.py

