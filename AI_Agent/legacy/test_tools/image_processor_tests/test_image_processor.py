"""
Image Processor Test Tool
Tests all image processing operations using local models
"""

import sys
import os
from PIL import Image
import torch
from transformers import (
    BlipProcessor,
    BlipForConditionalGeneration,
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)

def test_blip_model():
    """Test BLIP image captioning model"""
    print("\n" + "="*50)
    print("Testing BLIP Image Captioning Model")
    print("="*50)
    
    try:
        processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to("cpu")
        
        print("✅ BLIP Model: Loaded successfully")
        
        # Create a dummy test image (1x1 pixel) for testing model loading
        test_image = Image.new('RGB', (224, 224), color='red')
        
        inputs = processor(test_image, return_tensors="pt").to("cpu")
        outputs = model.generate(
            **inputs,
            max_length=30,
            num_beams=3,
            do_sample=True,
            temperature=0.7
        )
        
        caption = processor.decode(outputs[0], skip_special_tokens=True)
        print(f"✅ BLIP Model: Working")
        print(f"   Test caption: {caption}")
        return True, processor, model
    except Exception as e:
        print(f"❌ BLIP Model: Failed - {e}")
        return False, None, None

def test_story_model():
    """Test story generation model (FLAN-T5)"""
    print("\n" + "="*50)
    print("Testing Story Generation Model (FLAN-T5)")
    print("="*50)
    
    try:
        tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
        model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base").to("cpu")
        
        print("✅ Story Model: Loaded successfully")
        
        test_prompt = "Write a creative description of a beautiful sunset."
        inputs = tokenizer(test_prompt, return_tensors="pt", truncation=True, max_length=512).to("cpu")
        
        outputs = model.generate(
            inputs.input_ids,
            attention_mask=inputs.attention_mask,
            max_length=200,
            num_beams=4,
            temperature=0.9
        )
        
        story = tokenizer.decode(outputs[0], skip_special_tokens=True)
        print(f"✅ Story Model: Working")
        print(f"   Test story: {story[:100]}...")
        return True
    except Exception as e:
        print(f"❌ Story Model: Failed - {e}")
        return False

def test_image_processing(image_path=None, processor=None, model=None):
    """Test full image processing pipeline"""
    print("\n" + "="*50)
    print("Testing Image Processing Pipeline")
    print("="*50)
    
    if image_path and os.path.exists(image_path):
        try:
            if processor is None or model is None:
                return False
            
            image = Image.open(image_path).convert("RGB")
            inputs = processor(image, return_tensors="pt").to("cpu")
            
            # Short caption
            outputs = model.generate(
                **inputs,
                max_length=30,
                num_beams=3,
                do_sample=True,
                temperature=0.7
            )
            caption = processor.decode(outputs[0], skip_special_tokens=True)
            
            print(f"✅ Image Processing: Working")
            print(f"   Image: {os.path.basename(image_path)}")
            print(f"   Caption: {caption}")
            return True
        except Exception as e:
            print(f"❌ Image Processing: Failed - {e}")
            return False
    else:
        print("⚠️ No test image provided. Skipping full pipeline test.")
        print("   To test with an image, provide path: python test_image_processor.py <image_path>")
        return None

def main():
    """Run all tests"""
    print("\n" + "="*50)
    print("IMAGE PROCESSOR TEST SUITE")
    print("="*50)
    print("Testing all image processing models (local only, no API)")
    
    blip_result, processor, model = test_blip_model()
    story_result = test_story_model()
    
    # Test with image if provided
    image_path = sys.argv[1] if len(sys.argv) > 1 else None
    image_result = test_image_processing(image_path, processor, model)
    
    results = {
        "BLIP Model": blip_result,
        "Story Model": story_result,
    }
    
    if image_result is not None:
        results["Image Processing"] = image_result
    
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

