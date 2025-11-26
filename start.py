#!/usr/bin/env python3
"""
NeuraLens Startup Script
This script initializes and starts the NeuraLens application
"""

import os
import sys
import subprocess
import time
import requests
from pathlib import Path

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        'tensorflow', 'opencv-python', 'flask', 'flask-cors',
        'numpy', 'pillow', 'matplotlib', 'scikit-learn', 'pandas'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"  ✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"  ❌ {package}")
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Installing missing packages...")
        
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✅ Dependencies installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies. Please run: pip install -r requirements.txt")
            return False
    
    return True

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    directories = ['models', 'uploads', 'static/css', 'static/js', 'templates']
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  ✅ {directory}")

def check_model():
    """Check if model exists, train if not"""
    model_path = 'models/neuralens_model.h5'
    
    if not os.path.exists(model_path):
        print("🤖 No trained model found. Training model...")
        print("This may take a few minutes...")
        
        try:
            # Import and run training
            from train_model import train_model
            model, history = train_model()
            print("✅ Model training completed!")
        except Exception as e:
            print(f"❌ Model training failed: {e}")
            print("Continuing with new model...")
    else:
        print("✅ Pre-trained model found!")

def start_server():
    """Start the Flask server"""
    print("🚀 Starting NeuraLens server...")
    print("=" * 50)
    print("NeuraLens - Predictive Vision System")
    print("=" * 50)
    print("🌐 Web Interface: http://localhost:5000")
    print("🔧 API Health: http://localhost:5000/api/health")
    print("📊 API Predict: http://localhost:5000/api/predict")
    print("=" * 50)
    print("Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        # Start the Flask app
        from app import app
        app.run(debug=False, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 NeuraLens server stopped.")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

def main():
    """Main startup function"""
    print("NeuraLens Startup")
    print("=" * 30)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required.")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Check/train model
    check_model()
    
    # Start server
    start_server()

if __name__ == "__main__":
    main()
