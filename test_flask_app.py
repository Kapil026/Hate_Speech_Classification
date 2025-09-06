#!/usr/bin/env python3
"""
Simple test script for the Flask hate speech classification app
"""

import requests
import json
import time

def test_flask_app():
    """Test the Flask application endpoints"""
    
    base_url = "http://localhost:8080"
    
    print("🧪 Testing Flask Hate Speech Classification App (app_flask.py)")
    print("=" * 50)
    
    # Test 1: Health check
    print("\n1. Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/api/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to Flask app. Make sure it's running on port 8080.")
        return False
    
    # Test 2: Test with safe text
    print("\n2. Testing with safe text...")
    safe_text = "Hello, this is a friendly message. How are you doing today?"
    
    try:
        response = requests.post(
            f"{base_url}/api/predict",
            json={"text": safe_text},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Safe text test passed:")
            print(f"   Text: {data['text']}")
            print(f"   Prediction: {data['prediction']}")
            print(f"   Is Hate Speech: {data['is_hate_speech']}")
        else:
            print(f"❌ Safe text test failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Safe text test error: {e}")
    
    # Test 3: Test with potentially problematic text
    print("\n3. Testing with potentially problematic text...")
    test_text = "This is a test message that might contain offensive content."
    
    try:
        response = requests.post(
            f"{base_url}/api/predict",
            json={"text": test_text},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Test text analysis passed:")
            print(f"   Text: {data['text']}")
            print(f"   Prediction: {data['prediction']}")
            print(f"   Is Hate Speech: {data['is_hate_speech']}")
        else:
            print(f"❌ Test text analysis failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Test text analysis error: {e}")
    
    # Test 4: Test error handling
    print("\n4. Testing error handling...")
    
    # Test with empty text
    try:
        response = requests.post(
            f"{base_url}/api/predict",
            json={"text": ""},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print("✅ Empty text error handling works correctly")
        else:
            print(f"❌ Empty text error handling failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Empty text error handling test error: {e}")
    
    # Test with missing text field
    try:
        response = requests.post(
            f"{base_url}/api/predict",
            json={},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print("✅ Missing text field error handling works correctly")
        else:
            print(f"❌ Missing text field error handling failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Missing text field error handling test error: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Testing completed!")
    print("\nTo use the web interface, open your browser and go to:")
    print(f"   {base_url}")
    
    return True

if __name__ == "__main__":
    test_flask_app() 