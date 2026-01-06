"""
Quick test script for RTX 4090 AI Server
Tests all endpoints to verify everything works
"""

import requests
import json
import time

BASE_URL = "http://localhost:8501"

def print_section(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_endpoint(method, endpoint, data=None, description=""):
    """Test an API endpoint"""
    try:
        url = f"{BASE_URL}{endpoint}"
        print(f"\n📡 Testing: {method} {endpoint}")
        if description:
            print(f"   {description}")
        
        if method == "GET":
            response = requests.get(url, timeout=10)
        elif method == "POST":
            response = requests.post(url, json=data, timeout=60)
        
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Success!")
            if isinstance(result, dict):
                # Print key info
                if "status" in result:
                    print(f"   Status: {result['status']}")
                if "model" in result:
                    print(f"   Model: {result['model']}")
                if "processing_time" in result:
                    print(f"   Time: {result['processing_time']}s")
                if "response" in result:
                    preview = result['response'][:100]
                    print(f"   Response: {preview}...")
            return True
        else:
            print(f"   ❌ Error: {response.text[:200]}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"   ❌ Connection failed - Is server running?")
        return False
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
        return False

def main():
    print_section("RTX 4090 AI Server - Test Suite")
    
    # Test 1: Root endpoint
    print_section("1. Root Endpoint Test")
    test_endpoint("GET", "/", description="Basic health check")
    
    # Test 2: Health check
    print_section("2. Health Check")
    health = test_endpoint("GET", "/health", description="Detailed system status")
    
    # Test 3: List models
    print_section("3. List Models")
    test_endpoint("GET", "/models", description="List available Ollama models")
    
    # Test 4: LLM Chat (if Ollama available)
    print_section("4. LLM Chat Test")
    chat_data = {
        "prompt": "Hello! Can you tell me what 2+2 equals?",
        "model": "qwen2.5:7b"
    }
    chat_works = test_endpoint("POST", "/chat", chat_data, 
                              description="Test Qwen model chat")
    
    # Test 5: Code generation
    if chat_works:
        print_section("5. Code Generation Test")
        code_data = {
            "prompt": "Write a Python function to calculate factorial",
            "model": "codellama:7b",
            "task_type": "code"
        }
        test_endpoint("POST", "/chat", code_data,
                     description="Test CodeLlama for code generation")
    
    # Test 6: Existing /process endpoint (should still work)
    print_section("6. Existing Process Endpoint")
    process_data = {
        "task": "chat",
        "input": "This is a test message"
    }
    test_endpoint("POST", "/process", process_data,
                 description="Test existing /process endpoint")
    
    # Summary
    print_section("Test Summary")
    print("✅ Basic tests completed!")
    print("\nIf all tests passed, your server is ready!")
    print(f"\nNext steps:")
    print(f"1. Update your React app to use: {BASE_URL}/chat")
    print(f"2. Test from your phone/another device")
    print(f"3. Check GPU usage: nvidia-smi")
    print("\n" + "="*60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ Test interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Test failed: {str(e)}")

