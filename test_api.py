"""
Test script for NeuraLens API
"""

import requests
import json
import os
import numpy as np
from PIL import Image
import io

def create_test_image():
    """
    Create a synthetic test image for API testing
    """
    # Create a simple test image
    img = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
    
    # Add some structure to make it more realistic
    center_x, center_y = 112, 112
    cv2.circle(img, (center_x, center_y), 30, (100, 150, 200), -1)
    cv2.circle(img, (center_x, center_y), 20, (50, 100, 150), -1)
    cv2.circle(img, (center_x, center_y), 10, (0, 50, 100), -1)
    
    # Convert to PIL Image
    pil_img = Image.fromarray(img)
    
    # Save to bytes
    img_bytes = io.BytesIO()
    pil_img.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    return img_bytes

def test_health_endpoint():
    """
    Test the health check endpoint
    """
    print("Testing health endpoint...")
    try:
        response = requests.get('http://localhost:5000/api/health')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_predict_endpoint():
    """
    Test the prediction endpoint
    """
    print("Testing prediction endpoint...")
    try:
        # Create test image
        test_img = create_test_image()
        
        # Prepare files for upload
        files = {'file': ('test_image.png', test_img, 'image/png')}
        
        # Make request
        response = requests.post('http://localhost:5000/api/predict', files=files)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Prediction successful!")
            print(f"Overall risk: {data.get('overall_risk', 'Unknown')}")
            
            print("\nDetailed predictions:")
            for pred in data.get('predictions', []):
                condition = pred.get('condition', 'Unknown')
                confidence = pred.get('confidence', 0)
                risk_level = pred.get('risk_level', 'Unknown')
                print(f"  {condition}: {confidence:.3f} ({risk_level})")
            
            return True
        else:
            print(f"❌ Prediction failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Prediction error: {e}")
        return False

def test_invalid_file():
    """
    Test with invalid file type
    """
    print("Testing invalid file handling...")
    try:
        # Create a text file instead of image
        files = {'file': ('test.txt', b'This is not an image', 'text/plain')}
        
        response = requests.post('http://localhost:5000/api/predict', files=files)
        
        if response.status_code == 400:
            data = response.json()
            print(f"✅ Invalid file correctly rejected: {data.get('error', 'Unknown error')}")
            return True
        else:
            print(f"❌ Invalid file not properly handled: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Invalid file test error: {e}")
        return False

def test_large_file():
    """
    Test with oversized file
    """
    print("Testing large file handling...")
    try:
        # Create a large image (simulate > 16MB)
        large_img = np.random.randint(0, 255, (2000, 2000, 3), dtype=np.uint8)
        pil_img = Image.fromarray(large_img)
        
        img_bytes = io.BytesIO()
        pil_img.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        
        files = {'file': ('large_image.png', img_bytes, 'image/png')}
        
        response = requests.post('http://localhost:5000/api/predict', files=files)
        
        if response.status_code == 400:
            data = response.json()
            print(f"✅ Large file correctly rejected: {data.get('error', 'Unknown error')}")
            return True
        else:
            print(f"❌ Large file not properly handled: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Large file test error: {e}")
        return False

def run_all_tests():
    """
    Run all API tests
    """
    print("NeuraLens API Test Suite")
    print("=" * 50)
    
    tests = [
        test_health_endpoint,
        test_predict_endpoint,
        test_invalid_file,
        test_large_file
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
            print()  # Add spacing between tests
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
            print()
    
    print("=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! API is working correctly.")
    else:
        print("⚠️  Some tests failed. Please check the API implementation.")
    
    return passed == total

if __name__ == "__main__":
    # Check if server is running
    try:
        response = requests.get('http://localhost:5000/api/health', timeout=5)
        print("Server is running. Starting tests...\n")
        run_all_tests()
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running. Please start the Flask app first:")
        print("   python app.py")
    except Exception as e:
        print(f"❌ Error connecting to server: {e}")
