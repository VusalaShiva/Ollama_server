# Audio Processor Test Tools

Test tools for Audio Processing operations using local models.

## Models Used

- **Speech-to-Text (ASR)**: `openai/whisper-tiny` (local)
- **Text-to-Speech (TTS)**: `facebook/mms-tts-eng` (local)

## Running Tests

```bash
python test_audio_processor.py
```

**Note**: You'll need to provide a test audio file (WAV, MP3) for ASR testing.

## Test Operations

1. **Speech-to-Text** - Test audio transcription
2. **Text-to-Speech** - Test speech generation

## Expected Behavior

- Whisper model loads locally
- MMS-TTS model loads locally
- Audio processing completes successfully
- Generated audio is saved to file

