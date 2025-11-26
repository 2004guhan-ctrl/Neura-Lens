from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import cv2
import numpy as np
from PIL import Image
import base64
import io
import os
from werkzeug.utils import secure_filename
import json

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(image_path):
    """
    Preprocess the uploaded image for analysis
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError("Could not read image")
        
        # Convert BGR to RGB
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Resize to standard size
        img = cv2.resize(img, (224, 224))
        
        # Normalize pixel values
        img = img.astype(np.float32) / 255.0
        
        return img
    except Exception as e:
        raise ValueError(f"Error preprocessing image: {str(e)}")

def mock_prediction(image):
    """
    Mock prediction function (replace with actual model when available)
    """
    # Generate mock predictions
    conditions = [
        'Diabetes Risk',
        'Hypertension Risk', 
        'Stress/Fatigue',
        'Neurological Indicators',
        'General Health Anomaly'
    ]
    
    results = []
    for condition in conditions:
        # Generate random confidence scores for demo
        confidence = np.random.uniform(0.1, 0.8)
        results.append({
            'condition': condition,
            'confidence': float(confidence),
            'risk_level': get_risk_level(confidence)
        })
    
    return results

def get_risk_level(confidence):
    """
    Categorize confidence score into risk levels
    """
    if confidence < 0.3:
        return 'Low'
    elif confidence < 0.6:
        return 'Medium'
    else:
        return 'High'

def calculate_overall_risk(results):
    """
    Calculate overall risk assessment
    """
    high_risk_count = sum(1 for r in results if r['risk_level'] == 'High')
    medium_risk_count = sum(1 for r in results if r['risk_level'] == 'Medium')
    
    if high_risk_count > 0:
        return 'High'
    elif medium_risk_count > 1:
        return 'Medium'
    else:
        return 'Low'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'message': 'NeuraLens API is running',
        'model_loaded': True,
        'version': '1.0.0'
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Preprocess image
        processed_img = preprocess_image(filepath)
        
        # Make prediction (mock for now)
        predictions = mock_prediction(processed_img)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify({
            'success': True,
            'predictions': predictions,
            'overall_risk': calculate_overall_risk(predictions),
            'note': 'This is a demo version with mock predictions'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/train', methods=['POST'])
def train_model():
    """
    Endpoint for model training (placeholder for future implementation)
    """
    return jsonify({
        'message': 'Training endpoint - to be implemented',
        'status': 'not_implemented'
    })

if __name__ == '__main__':
    print("Starting NeuraLens Server...")
    print("Web Interface: http://localhost:5000")
    print("API Health: http://localhost:5000/api/health")
    app.run(debug=True, host='0.0.0.0', port=5000)