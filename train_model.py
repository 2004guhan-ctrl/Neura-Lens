"""
NeuraLens Model Training Script
This script trains the CNN model for health diagnostics using synthetic data
"""

import tensorflow as tf
import numpy as np
import cv2
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
import json

def create_synthetic_dataset(num_samples=1000, img_size=(224, 224)):
    """
    Create synthetic dataset for training (in real implementation, use medical datasets)
    """
    print("Creating synthetic dataset...")
    
    X = []
    y = []
    
    # Generate synthetic images with different characteristics
    for i in range(num_samples):
        # Create base image
        img = np.random.randint(0, 255, (*img_size, 3), dtype=np.uint8)
        
        # Add some structure to make it more realistic
        # Simulate eye-like patterns
        center_x, center_y = img_size[0] // 2, img_size[1] // 2
        
        # Add circular patterns (simulating iris)
        cv2.circle(img, (center_x, center_y), 30, (100, 150, 200), -1)
        cv2.circle(img, (center_x, center_y), 20, (50, 100, 150), -1)
        cv2.circle(img, (center_x, center_y), 10, (0, 50, 100), -1)
        
        # Add some noise and variations
        noise = np.random.normal(0, 25, img.shape)
        img = np.clip(img.astype(np.float32) + noise, 0, 255).astype(np.uint8)
        
        # Apply some filters to simulate different conditions
        if i % 4 == 0:  # Simulate diabetes-related changes
            img = cv2.addWeighted(img, 0.8, np.zeros_like(img), 0.2, 0)
        elif i % 4 == 1:  # Simulate hypertension-related changes
            img = cv2.addWeighted(img, 1.2, np.zeros_like(img), -0.2, 0)
        elif i % 4 == 2:  # Simulate stress/fatigue
            img = cv2.addWeighted(img, 0.9, np.zeros_like(img), 0.1, 0)
        else:  # Normal
            pass
        
        X.append(img)
        
        # Create labels (5 conditions)
        label = np.zeros(5)
        condition_idx = i % 5
        label[condition_idx] = 1
        y.append(label)
    
    return np.array(X), np.array(y)

def create_model():
    """
    Create the CNN model architecture
    """
    model = tf.keras.Sequential([
        # Input layer
        tf.keras.layers.Input(shape=(224, 224, 3)),
        
        # Convolutional layers
        tf.keras.layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling2D((2, 2)),
        tf.keras.layers.Dropout(0.25),
        
        tf.keras.layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling2D((2, 2)),
        tf.keras.layers.Dropout(0.25),
        
        tf.keras.layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling2D((2, 2)),
        tf.keras.layers.Dropout(0.25),
        
        tf.keras.layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.MaxPooling2D((2, 2)),
        tf.keras.layers.Dropout(0.25),
        
        # Global Average Pooling
        tf.keras.layers.GlobalAveragePooling2D(),
        
        # Dense layers
        tf.keras.layers.Dense(512, activation='relu'),
        tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.Dropout(0.3),
        
        # Output layer for 5 health conditions
        tf.keras.layers.Dense(5, activation='sigmoid', name='predictions')
    ])
    
    return model

def train_model():
    """
    Train the model with data augmentation and callbacks
    """
    print("Initializing model training...")
    
    # Create model
    model = create_model()
    
    # Compile model
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss='binary_crossentropy',
        metrics=['accuracy', 'precision', 'recall']
    )
    
    print("Model architecture:")
    model.summary()
    
    # Create synthetic dataset
    X, y = create_synthetic_dataset(num_samples=2000)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Normalize pixel values
    X_train = X_train.astype(np.float32) / 255.0
    X_test = X_test.astype(np.float32) / 255.0
    
    # Data augmentation
    datagen = ImageDataGenerator(
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        zoom_range=0.2,
        brightness_range=[0.8, 1.2]
    )
    
    # Callbacks
    callbacks = [
        EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True,
            verbose=1
        ),
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=5,
            min_lr=1e-7,
            verbose=1
        ),
        ModelCheckpoint(
            'models/neuralens_model.h5',
            monitor='val_loss',
            save_best_only=True,
            verbose=1
        )
    ]
    
    # Create models directory
    os.makedirs('models', exist_ok=True)
    
    # Train model
    print("Starting training...")
    history = model.fit(
        datagen.flow(X_train, y_train, batch_size=32),
        epochs=50,
        validation_data=(X_test, y_test),
        callbacks=callbacks,
        verbose=1
    )
    
    # Evaluate model
    print("\nEvaluating model...")
    test_loss, test_accuracy, test_precision, test_recall = model.evaluate(
        X_test, y_test, verbose=1
    )
    
    print(f"\nTest Results:")
    print(f"Loss: {test_loss:.4f}")
    print(f"Accuracy: {test_accuracy:.4f}")
    print(f"Precision: {test_precision:.4f}")
    print(f"Recall: {test_recall:.4f}")
    
    # Save training history
    history_dict = {
        'loss': history.history['loss'],
        'accuracy': history.history['accuracy'],
        'val_loss': history.history['val_loss'],
        'val_accuracy': history.history['val_accuracy']
    }
    
    with open('models/training_history.json', 'w') as f:
        json.dump(history_dict, f, indent=2)
    
    # Plot training history
    plot_training_history(history)
    
    print("\nModel training completed!")
    print("Model saved to: models/neuralens_model.h5")
    
    return model, history

def plot_training_history(history):
    """
    Plot training history
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
    
    # Plot accuracy
    ax1.plot(history.history['accuracy'], label='Training Accuracy')
    ax1.plot(history.history['val_accuracy'], label='Validation Accuracy')
    ax1.set_title('Model Accuracy')
    ax1.set_xlabel('Epoch')
    ax1.set_ylabel('Accuracy')
    ax1.legend()
    ax1.grid(True)
    
    # Plot loss
    ax2.plot(history.history['loss'], label='Training Loss')
    ax2.plot(history.history['val_loss'], label='Validation Loss')
    ax2.set_title('Model Loss')
    ax2.set_xlabel('Epoch')
    ax2.set_ylabel('Loss')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    plt.savefig('models/training_history.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_sample_predictions():
    """
    Create sample predictions for testing
    """
    print("Creating sample predictions...")
    
    # Load trained model
    model = tf.keras.models.load_model('models/neuralens_model.h5')
    
    # Create sample images
    sample_images, _ = create_synthetic_dataset(num_samples=5)
    sample_images = sample_images.astype(np.float32) / 255.0
    
    # Make predictions
    predictions = model.predict(sample_images)
    
    # Display results
    conditions = [
        'Diabetes Risk',
        'Hypertension Risk',
        'Stress/Fatigue',
        'Neurological Indicators',
        'General Health Anomaly'
    ]
    
    print("\nSample Predictions:")
    print("-" * 50)
    
    for i, pred in enumerate(predictions):
        print(f"\nSample {i+1}:")
        for j, condition in enumerate(conditions):
            confidence = pred[j]
            risk_level = "Low" if confidence < 0.3 else "Medium" if confidence < 0.6 else "High"
            print(f"  {condition}: {confidence:.3f} ({risk_level})")

if __name__ == "__main__":
    print("NeuraLens Model Training")
    print("=" * 50)
    
    # Check if model already exists
    if os.path.exists('models/neuralens_model.h5'):
        print("Pre-trained model found. Skipping training.")
        print("To retrain, delete the existing model file.")
    else:
        # Train model
        model, history = train_model()
        
        # Create sample predictions
        create_sample_predictions()
    
    print("\nTraining script completed!")
