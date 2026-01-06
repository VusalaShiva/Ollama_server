"""
Text Processor Test Tool
Tests all text processing operations using local models
"""

import sys
import os

# Add parent directory to path to import text_processing
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../Text_processing'))

import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM,
    AutoModelForQuestionAnswering,
    pipeline
)

def test_chat_model():
    """Test chat/conversational model"""
    print("\n" + "="*50)
    print("Testing Chat Model (FLAN-T5)")
    print("="*50)
    
    try:
        tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
        model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base").to("cpu")
        
        test_prompt = "What is artificial intelligence?"
        inputs = tokenizer(test_prompt, return_tensors="pt", truncation=True, max_length=512).to("cpu")
        
        outputs = model.generate(
            inputs.input_ids,
            attention_mask=inputs.attention_mask,
            max_length=100,
            num_beams=3,
            temperature=0.7
        )
        
        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        print(f"✅ Chat Model: Working")
        print(f"   Input: {test_prompt}")
        print(f"   Output: {response[:100]}...")
        return True
    except Exception as e:
        print(f"❌ Chat Model: Failed - {e}")
        return False

def test_qa_model():
    """Test Q&A model"""
    print("\n" + "="*50)
    print("Testing Q&A Model (RoBERTa)")
    print("="*50)
    
    try:
        qa_pipeline = pipeline(
            "question-answering",
            model="deepset/roberta-base-squad2",
            device=-1
        )
        
        context = "Artificial intelligence is the simulation of human intelligence by machines."
        question = "What is artificial intelligence?"
        
        result = qa_pipeline(question=question, context=context)
        print(f"✅ Q&A Model: Working")
        print(f"   Question: {question}")
        print(f"   Answer: {result['answer']}")
        print(f"   Confidence: {result.get('score', 0):.2%}")
        return True
    except Exception as e:
        print(f"❌ Q&A Model: Failed - {e}")
        return False

def test_summarizer():
    """Test summarization model"""
    print("\n" + "="*50)
    print("Testing Summarization Model (BART)")
    print("="*50)
    
    try:
        summarizer_pipeline = pipeline(
            "summarization",
            model="facebook/bart-large-cnn",
            device=-1
        )
        
        text = """
        Artificial intelligence (AI) is intelligence demonstrated by machines, in contrast to the natural intelligence displayed by humans and animals. 
        Leading AI textbooks define the field as the study of intelligent agents: any device that perceives its environment and takes actions that maximize 
        its chance of achieving its goals. The term artificial intelligence had previously been used to describe machines that mimic and display human cognitive 
        abilities such as learning and problem-solving.
        """
        
        result = summarizer_pipeline(text, max_length=100, min_length=30, do_sample=False)
        summary = result[0]['summary_text'] if isinstance(result, list) else result.get('summary_text', '')
        
        print(f"✅ Summarization Model: Working")
        print(f"   Original length: {len(text)} chars")
        print(f"   Summary: {summary}")
        return True
    except Exception as e:
        print(f"❌ Summarization Model: Failed - {e}")
        return False

def test_translator():
    """Test translation model"""
    print("\n" + "="*50)
    print("Testing Translation Model (NLLB)")
    print("="*50)
    
    try:
        translator_pipeline = pipeline(
            "translation",
            model="facebook/nllb-200-distilled-600M",
            device=-1
        )
        
        text = "Hello, how are you?"
        result = translator_pipeline(text, src_lang="eng_Latn", tgt_lang="fra_Latn")
        
        translation = result[0].get("translation_text", "") if isinstance(result, list) else result.get("translation_text", "")
        
        print(f"✅ Translation Model: Working")
        print(f"   English: {text}")
        print(f"   French: {translation}")
        return True
    except Exception as e:
        print(f"❌ Translation Model: Failed - {e}")
        return False

def main():
    """Run all tests"""
    print("\n" + "="*50)
    print("TEXT PROCESSOR TEST SUITE")
    print("="*50)
    print("Testing all text processing models (local only, no API)")
    
    results = {
        "Chat Model": test_chat_model(),
        "Q&A Model": test_qa_model(),
        "Summarization Model": test_summarizer(),
        "Translation Model": test_translator()
    }
    
    print("\n" + "="*50)
    print("TEST SUMMARY")
    print("="*50)
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print("\n⚠️ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    exit(main())

