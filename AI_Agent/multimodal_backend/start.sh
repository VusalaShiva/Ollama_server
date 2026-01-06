#!/bin/bash

# Start script for Multimodal AI Backend

echo "🚀 Starting CtrlChecks Multimodal AI Backend..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Check for Ollama
if ! command -v ollama &> /dev/null; then
    echo "⚠️  WARNING: Ollama not found!"
    echo "   Please install Ollama from: https://ollama.ai/download"
    echo "   Then download models: ollama pull qwen2.5:7b"
fi

# Start server
echo "✅ Starting FastAPI server on http://localhost:8000"
echo "📖 API docs available at http://localhost:8000/docs"
echo ""
python main.py

