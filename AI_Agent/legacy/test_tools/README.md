# 🧪 Processor Test Tools

This directory contains test tools organized by operation type for testing Text, Image, and Audio processors.

## 📁 Structure

```
test_tools/
├── README.md (this file)
├── text_processor_tests/
│   ├── test_text_processor.py
│   └── README.md
├── image_processor_tests/
│   ├── test_image_processor.py
│   └── README.md
└── audio_processor_tests/
    ├── test_audio_processor.py
    └── README.md
```

## 🚀 Quick Start

### Running Tests

1. **Text Processor Tests:**
   ```bash
   cd text_processor_tests
   python test_text_processor.py
   ```

2. **Image Processor Tests:**
   ```bash
   cd image_processor_tests
   python test_image_processor.py
   ```

3. **Audio Processor Tests:**
   ```bash
   cd audio_processor_tests
   python test_audio_processor.py
   ```

## 📋 Requirements

All test tools use **local models only** (no Hugging Face API required):
- **Text**: Uses transformers library with local models (FLAN-T5, BART, RoBERTa, NLLB)
- **Image**: Uses transformers library with BLIP models
- **Audio**: Uses transformers library with Whisper and MMS-TTS

## 🔧 Installation

Install dependencies:
```bash
pip install torch transformers pillow soundfile librosa numpy
```

## 📝 Notes

- All models are loaded locally using the `transformers` library
- No API keys or external services required
- Tests can be run independently for each processor type
- Models are cached after first load for faster subsequent runs

