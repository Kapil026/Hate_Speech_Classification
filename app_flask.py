from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
import sys
import pickle
import re

app = Flask(__name__)
CORS(app)

# Mock prediction function (you can replace this with your actual model)
def mock_predict(text):
    """
    Mock prediction function for demonstration.
    In a real scenario, this would use your trained model.
    """
    # Simple keyword-based detection for demonstration
    hate_keywords = [
        'hate', 'kill', 'death', 'stupid', 'idiot', 'dumb', 'ugly', 'fat',
        'racist', 'sexist', 'homophobic', 'nazi', 'terrorist', 'criminal'
    ]
    
    # Clean and lowercase the text
    text_lower = text.lower()
    
    # Count hate keywords
    hate_count = sum(1 for keyword in hate_keywords if keyword in text_lower)
    
    # Simple rule-based classification
    if hate_count >= 2:
        return "hate and abusive", True
    elif hate_count == 1:
        return "potentially offensive", False
    else:
        return "no hate", False

def load_tokenizer():
    """Load the tokenizer if available"""
    try:
        with open('tokenizer.pickle', 'rb') as handle:
            return pickle.load(handle)
    except:
        return None

# Initialize the application
def initialize_model():
    """Initialize any required components"""
    try:
        # Try to load tokenizer
        tokenizer = load_tokenizer()
        if tokenizer:
            print("✅ Tokenizer loaded successfully!")
        else:
            print("⚠️  Tokenizer not found, using mock prediction")
        return True
    except Exception as e:
        print(f"⚠️  Model initialization warning: {e}")
        return True

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for hate speech classification"""
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': 'No text provided',
                'message': 'Please provide text in the request body'
            }), 400
        
        text = data['text']
        
        if not text.strip():
            return jsonify({
                'error': 'Empty text',
                'message': 'Please provide non-empty text'
            }), 400
        
        # Make prediction using mock function
        prediction, is_hate = mock_predict(text)
        
        # Determine confidence based on prediction
        if is_hate:
            confidence = "High"
        elif prediction == "potentially offensive":
            confidence = "Medium"
        else:
            confidence = "High"
        
        return jsonify({
            'success': True,
            'text': text,
            'prediction': prediction,
            'is_hate_speech': is_hate,
            'confidence': confidence,
            'model_info': 'Mock prediction model (demo mode)'
        })
        
    except Exception as e:
        return jsonify({
            'error': 'Server error',
            'message': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': True,
        'model_type': 'mock_demo'
    })

@app.route('/api/train', methods=['POST'])
def train_model():
    """Endpoint to trigger model training (placeholder)"""
    return jsonify({
        'message': 'Training endpoint - not implemented in demo mode',
        'note': 'Use the original training pipeline to train the actual model'
    })

if __name__ == '__main__':
    print("🚀 Starting Simplified Hate Speech Classification Flask App")
    print("=" * 60)
    
    print("📦 Initializing components...")
    initialize_model()
    
    print("🌐 Starting web server...")
    print("📍 Server will be available at: http://localhost:8080")
    print("🔄 Press Ctrl+C to stop the server")
    print("⚠️  Note: This is running in demo mode with mock predictions")
    print("-" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=8080) 