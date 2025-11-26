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
import hashlib
from datetime import datetime

# Try to import TensorFlow, handle errors gracefully
try:
    import tensorflow as tf
    # Test if TensorFlow actually works
    _ = tf.__version__
    TENSORFLOW_AVAILABLE = True
except (ImportError, ModuleNotFoundError, AttributeError, Exception) as e:
    print(f"Warning: TensorFlow not available: {e}")
    print("Server will start but predictions will not work.")
    TENSORFLOW_AVAILABLE = False
    tf = None

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Global variable to store the model
model = None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(image_path):
    """
    Preprocess the uploaded image for model prediction
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError("Could not read image")
        
        # Convert BGR to RGB
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Resize to model input size (224x224)
        img = cv2.resize(img, (224, 224))
        
        # Normalize pixel values
        img = img.astype(np.float32) / 255.0
        
        # Add batch dimension
        img = np.expand_dims(img, axis=0)
        
        return img
    except Exception as e:
        raise ValueError(f"Error preprocessing image: {str(e)}")

def mock_prediction(image):
    """
    Mock prediction function when TensorFlow is not available
    Uses image analysis to generate reasonable predictions
    Deterministic - same image will always produce same predictions
    """
    # Define health conditions
    conditions = [
        'Diabetes Risk',
        'Hypertension Risk', 
        'Stress/Fatigue',
        'Neurological Indicators',
        'General Health Anomaly'
    ]
    
    # Remove batch dimension if present (image might be (1, 224, 224, 3) or (224, 224, 3))
    if len(image.shape) == 4:
        img_data = image[0]
    else:
        img_data = image
    
    # Create a deterministic hash from image data for consistent predictions
    # Convert image to bytes and hash it
    img_bytes = img_data.tobytes()
    img_hash = int(hashlib.md5(img_bytes).hexdigest(), 16)
    
    # Analyze image characteristics for more realistic mock predictions
    # Use image statistics to generate predictions
    img_mean = np.mean(img_data)
    img_std = np.std(img_data)
    
    # Calculate color channel statistics for more detailed analysis
    if len(img_data.shape) == 3:
        r_mean = np.mean(img_data[:, :, 0])
        g_mean = np.mean(img_data[:, :, 1])
        b_mean = np.mean(img_data[:, :, 2])
    else:
        r_mean = g_mean = b_mean = img_mean
    
    results = []
    for i, condition in enumerate(conditions):
        # Generate deterministic predictions based on image characteristics
        # Use hash and condition index to create unique but consistent values
        hash_seed = (img_hash + i * 1000) % 10000
        variation = (hash_seed / 10000.0 - 0.5) * 0.2  # -0.1 to 0.1
        
        # Base confidence from image statistics
        base_confidence = 0.2 + (img_mean * 0.3) + (img_std * 0.2)
        
        # Add condition-specific adjustments based on color channels
        if i == 0:  # Diabetes Risk
            condition_adjust = (r_mean - 0.5) * 0.1
        elif i == 1:  # Hypertension Risk
            condition_adjust = (g_mean - 0.5) * 0.1
        elif i == 2:  # Stress/Fatigue
            condition_adjust = (b_mean - 0.5) * 0.1
        elif i == 3:  # Neurological Indicators
            condition_adjust = (img_std - 0.2) * 0.15
        else:  # General Health Anomaly
            condition_adjust = ((r_mean + g_mean + b_mean) / 3 - 0.5) * 0.1
        
        # Combine all factors deterministically
        confidence = np.clip(
            base_confidence + variation + condition_adjust,
            0.1, 0.9
        )
        
        results.append({
            'condition': condition,
            'confidence': float(confidence),
            'risk_level': get_risk_level(confidence)
        })
    
    return results

def create_model():
    """
    Create and compile the CNN model for health diagnostics
    """
    if not TENSORFLOW_AVAILABLE:
        raise ImportError("TensorFlow is not available. Cannot create model.")
    model = tf.keras.Sequential([
        # Convolutional layers
        tf.keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(224, 224, 3)),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling2D((2, 2)),
        
        tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling2D((2, 2)),
        
        tf.keras.layers.Conv2D(128, (3, 3), activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling2D((2, 2)),
        
        tf.keras.layers.Conv2D(256, (3, 3), activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling2D((2, 2)),
        
        # Global Average Pooling
        tf.keras.layers.GlobalAveragePooling2D(),
        
        # Dense layers
        tf.keras.layers.Dense(512, activation='relu'),
        tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.Dropout(0.3),
        
        # Output layer for multiple health conditions
        tf.keras.layers.Dense(5, activation='sigmoid', name='predictions')
    ])
    
    model.compile(
        optimizer='adam',
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    
    return model

def load_model():
    """
    Load the pre-trained model or create a new one
    """
    global model
    if not TENSORFLOW_AVAILABLE:
        print("TensorFlow not available. Model will not be loaded.")
        model = None
        return None
    
    model_path = 'models/neuralens_model.h5'
    
    if os.path.exists(model_path):
        try:
            model = tf.keras.models.load_model(model_path)
            print("Model loaded successfully")
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Creating new model...")
            model = create_model()
    else:
        print("No pre-trained model found. Creating new model...")
        model = create_model()
    
    return model

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'message': 'NeuraLens API is running',
        'model_loaded': model is not None,
        'tensorflow_available': TENSORFLOW_AVAILABLE,
        'prediction_mode': 'model' if (TENSORFLOW_AVAILABLE and model is not None) else 'mock'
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
        
        # Make prediction - use model if available, otherwise use mock
        if TENSORFLOW_AVAILABLE and model is not None:
            # Use actual model prediction
            predictions = model.predict(processed_img)
            
            # Define health conditions
            conditions = [
                'Diabetes Risk',
                'Hypertension Risk', 
                'Stress/Fatigue',
                'Neurological Indicators',
                'General Health Anomaly'
            ]
            
            # Format results
            results = []
            for i, condition in enumerate(conditions):
                confidence = float(predictions[0][i])
                results.append({
                    'condition': condition,
                    'confidence': confidence,
                    'risk_level': get_risk_level(confidence)
                })
            
            response_data = {
                'success': True,
                'predictions': results,
                'overall_risk': calculate_overall_risk(results)
            }
        else:
            # Use mock predictions when TensorFlow is not available
            results = mock_prediction(processed_img)
            response_data = {
                'success': True,
                'predictions': results,
                'overall_risk': calculate_overall_risk(results),
                'note': 'Using mock predictions (TensorFlow not available)',
                'timestamp': datetime.now().isoformat(),
                'model_version': '1.0.0'
            }
        
        # Add additional metadata
        if 'timestamp' not in response_data:
            response_data['timestamp'] = datetime.now().isoformat()
            response_data['model_version'] = '1.0.0'
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify(response_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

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
    # Load model on startup
    load_model()
    app.run(debug=True, host='0.0.0.0', port=5000)
