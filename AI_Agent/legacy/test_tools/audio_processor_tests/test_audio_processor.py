"""
Audio Processor Test Tool
Tests all audio processing operations using local models
"""

import sys
import os
import tempfile
import soundfile as sf
import librosa
import numpy as np
from transformers import pipeline

def test_asr_model():
    """Test ASR (Whisper) model"""
    print("\n" + "="*50)
    print("Testing ASR Model (Whisper)")
    print("="*50)
    
    try:
        asr_pipeline = pipeline(
            "automatic-speech-recognition",
            model="openai/whisper-tiny",
            device=-1
        )
        
        print("✅ ASR Model: Loaded successfully")
        
        # Create a dummy audio signal for testing
        sample_rate = 16000
        duration = 1.0  # 1 second
        frequency = 440  # A4 note
        t = np.linspace(0, duration, int(sample_rate * duration))
        audio_signal = np.sin(2 * np.pi * frequency * t).astype(np.float32)
        
        # Test with dummy audio
        result = asr_pipeline({"array": audio_signal, "sampling_rate": sample_rate})
        print(f"✅ ASR Model: Working")
        print(f"   Test transcription: {result.get('text', 'No text')}")
        return True, asr_pipeline
    except Exception as e:
        print(f"❌ ASR Model: Failed - {e}")
        return False, None

def test_tts_model():
    """Test TTS (MMS-TTS) model"""
    print("\n" + "="*50)
    print("Testing TTS Model (MMS-TTS)")
    print("="*50)
    
    try:
        tts_pipeline = pipeline(
            "text-to-speech",
            model="facebook/mms-tts-eng",
            device=-1
        )
        
        print("✅ TTS Model: Loaded successfully")
        
        test_text = "Hello, this is a test of text to speech."
        result = tts_pipeline(test_text)
        
        audio = result["audio"]
        sr = result["sampling_rate"]
        
        print(f"✅ TTS Model: Working")
        print(f"   Input text: {test_text}")
        print(f"   Generated audio: {len(audio)} samples at {sr} Hz")
        
        # Save test audio
        output_path = "test_output.wav"
        sf.write(output_path, audio, sr)
        print(f"   Saved to: {output_path}")
        
        return True, tts_pipeline
    except Exception as e:
        print(f"❌ TTS Model: Failed - {e}")
        return False, None

def test_audio_processing(audio_path=None):
    """Test full audio processing pipeline"""
    print("\n" + "="*50)
    print("Testing Audio Processing Pipeline")
    print("="*50)
    
    if audio_path and os.path.exists(audio_path):
        try:
            asr_result, asr_pipeline = test_asr_model()
            if not asr_result or asr_pipeline is None:
                return False
            
            # Load audio file
            audio, sr = sf.read(audio_path)
            
            # Transcribe
            result = asr_pipeline({"array": audio, "sampling_rate": sr})
            transcription = result.get("text", "")
            
            print(f"✅ Audio Processing: Working")
            print(f"   Audio file: {os.path.basename(audio_path)}")
            print(f"   Transcription: {transcription}")
            return True
        except Exception as e:
            print(f"❌ Audio Processing: Failed - {e}")
            return False
    else:
        print("⚠️ No test audio file provided. Skipping full pipeline test.")
        print("   To test with audio, provide path: python test_audio_processor.py <audio_path>")
        return None

def main():
    """Run all tests"""
    print("\n" + "="*50)
    print("AUDIO PROCESSOR TEST SUITE")
    print("="*50)
    print("Testing all audio processing models (local only, no API)")
    
    asr_result, asr_pipeline = test_asr_model()
    tts_result, tts_pipeline = test_tts_model()
    
    # Test with audio file if provided
    audio_path = sys.argv[1] if len(sys.argv) > 1 else None
    audio_result = test_audio_processing(audio_path)
    
    results = {
        "ASR Model": asr_result,
        "TTS Model": tts_result,
    }
    
    if audio_result is not None:
        results["Audio Processing"] = audio_result
    
    print("\n" + "="*50)
    print("TEST SUMMARY")
    print("="*50)
    
    passed = sum(1 for v in results.values() if v is True)
    total = len([v for v in results.values() if v is not None])
    
    for test_name, result in results.items():
        if result is None:
            status = "⏭️ SKIP"
        elif result:
            status = "✅ PASS"
        else:
            status = "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total and total > 0:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print("\n⚠️ Some tests failed or were skipped. Please check the errors above.")
        return 1

if __name__ == "__main__":
    exit(main())

