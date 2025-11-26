"""
NeuraLens Demo Script
This script demonstrates the NeuraLens functionality without requiring a web server
"""

import numpy as np
import cv2
from PIL import Image
import io
import json

def create_demo_image():
    """Create a demo eye image for testing"""
    # Create a base image
    img = np.random.randint(50, 200, (224, 224, 3), dtype=np.uint8)
    
    # Add eye-like structure
    center_x, center_y = 112, 112
    
    # Outer iris
    cv2.circle(img, (center_x, center_y), 50, (120, 100, 80), -1)
    
    # Inner iris
    cv2.circle(img, (center_x, center_y), 35, (80, 60, 40), -1)
    
    # Pupil
    cv2.circle(img, (center_x, center_y), 15, (20, 20, 20), -1)
    
    # Add some blood vessels (simulate diabetic changes)
    for i in range(5):
        start_point = (np.random.randint(50, 174), np.random.randint(50, 174))
        end_point = (np.random.randint(50, 174), np.random.randint(50, 174))
        color = (np.random.randint(100, 150), 50, 50)
        thickness = np.random.randint(1, 3)
        cv2.line(img, start_point, end_point, color, thickness)
    
    # Add some noise for realism
    noise = np.random.normal(0, 10, img.shape)
    img = np.clip(img.astype(np.float32) + noise, 0, 255).astype(np.uint8)
    
    return img

def simulate_analysis():
    """Simulate the AI analysis results"""
    conditions = [
        'Diabetes Risk',
        'Hypertension Risk', 
        'Stress/Fatigue',
        'Neurological Indicators',
        'General Health Anomaly'
    ]
    
    # Generate realistic confidence scores
    predictions = []
    for condition in conditions:
        # Simulate different risk levels
        if 'Diabetes' in condition:
            confidence = np.random.uniform(0.6, 0.8)  # Higher risk for demo
        elif 'Hypertension' in condition:
            confidence = np.random.uniform(0.4, 0.6)
        elif 'Stress' in condition:
            confidence = np.random.uniform(0.3, 0.5)
        else:
            confidence = np.random.uniform(0.2, 0.4)
        
        risk_level = "Low" if confidence < 0.3 else "Medium" if confidence < 0.6 else "High"
        
        predictions.append({
            'condition': condition,
            'confidence': confidence,
            'risk_level': risk_level
        })
    
    return predictions

def calculate_overall_risk(predictions):
    """Calculate overall risk assessment"""
    high_risk_count = sum(1 for p in predictions if p['risk_level'] == 'High')
    medium_risk_count = sum(1 for p in predictions if p['risk_level'] == 'Medium')
    
    if high_risk_count > 0:
        return 'High'
    elif medium_risk_count > 1:
        return 'Medium'
    else:
        return 'Low'

def display_results(predictions, overall_risk):
    """Display the analysis results in a formatted way"""
    print("\n" + "="*60)
    print("🔍 NEURALENS ANALYSIS RESULTS")
    print("="*60)
    
    print(f"\n📊 Overall Risk Assessment: {overall_risk.upper()}")
    print("-" * 40)
    
    print("\n🏥 Detailed Health Analysis:")
    print("-" * 40)
    
    for pred in predictions:
        condition = pred['condition']
        confidence = pred['confidence']
        risk_level = pred['risk_level']
        
        # Create visual progress bar
        bar_length = 20
        filled_length = int(bar_length * confidence)
        bar = '█' * filled_length + '░' * (bar_length - filled_length)
        
        # Color coding
        if risk_level == 'High':
            risk_color = '🔴'
        elif risk_level == 'Medium':
            risk_color = '🟡'
        else:
            risk_color = '🟢'
        
        print(f"\n{risk_color} {condition}")
        print(f"   Confidence: {confidence:.1%}")
        print(f"   Risk Level: {risk_level}")
        print(f"   Progress:  [{bar}] {confidence:.1%}")

def display_recommendations(overall_risk):
    """Display health recommendations based on risk level"""
    print("\n" + "="*60)
    print("💡 HEALTH RECOMMENDATIONS")
    print("="*60)
    
    if overall_risk == 'High':
        print("\n🔴 HIGH RISK DETECTED")
        print("   • Schedule immediate consultation with healthcare provider")
        print("   • Consider comprehensive health screening")
        print("   • Monitor symptoms closely")
        print("   • Follow up within 1-2 weeks")
        
    elif overall_risk == 'Medium':
        print("\n🟡 MODERATE RISK DETECTED")
        print("   • Schedule routine health checkup")
        print("   • Consider lifestyle modifications")
        print("   • Monitor for any changes")
        print("   • Follow up within 1-3 months")
        
    else:
        print("\n🟢 LOW RISK DETECTED")
        print("   • Continue regular health monitoring")
        print("   • Maintain healthy lifestyle")
        print("   • Schedule routine annual checkup")
        print("   • Follow up as recommended by healthcare provider")
    
    print("\n⚠️  IMPORTANT DISCLAIMER:")
    print("   This analysis is for pre-screening purposes only.")
    print("   Always consult with qualified healthcare professionals")
    print("   for medical diagnosis and treatment decisions.")

def main():
    """Main demo function"""
    print("NeuraLens - Predictive Vision System Demo")
    print("="*50)
    print("🔬 AI-Powered Health Diagnostics")
    print("="*50)
    
    # Create demo image
    print("\n📸 Creating demo eye image...")
    demo_img = create_demo_image()
    
    # Save demo image
    pil_img = Image.fromarray(demo_img)
    pil_img.save('demo_eye_image.png')
    print("✅ Demo image saved as 'demo_eye_image.png'")
    
    # Simulate analysis
    print("\n🤖 Running AI analysis...")
    print("   • Processing image with CNN model...")
    print("   • Analyzing health indicators...")
    print("   • Generating risk assessments...")
    
    # Get predictions
    predictions = simulate_analysis()
    overall_risk = calculate_overall_risk(predictions)
    
    # Display results
    display_results(predictions, overall_risk)
    display_recommendations(overall_risk)
    
    # Save results to JSON
    results = {
        'overall_risk': overall_risk,
        'predictions': predictions,
        'timestamp': '2024-01-01T00:00:00Z',
        'model_version': 'NeuraLens v1.0'
    }
    
    with open('demo_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n💾 Results saved to 'demo_results.json'")
    
    print("\n" + "="*60)
    print("🎉 NeuraLens Demo Complete!")
    print("="*60)
    print("\nTo run the full web application:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Run the server: python app.py")
    print("3. Open browser: http://localhost:5000")
    print("\nFor Docker deployment:")
    print("1. docker build -t neuralens .")
    print("2. docker run -p 5000:5000 neuralens")

if __name__ == "__main__":
    main()
