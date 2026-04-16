"""
Smart Electricity Usage Risk Predictor - Flask Web Application
Web interface for electricity consumption prediction system.
"""

import os
from pathlib import Path
import pandas as pd
from flask import Flask, render_template, request, jsonify

from src.data_generator import SyntheticDataGenerator
from src.preprocessing import DataPreprocessor
from src.model import ElectricityUsageModel
from src.recommendations import RecommendationEngine


# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'electricity_predictor_secret_key'

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / 'models' / 'electricity_model.pkl'
DATASET_PATH = BASE_DIR / 'data' / 'electricity_data.csv'

# Initialize components
generator = SyntheticDataGenerator()
preprocessor = DataPreprocessor()
model = ElectricityUsageModel()
recommendations_engine = RecommendationEngine()

# Global variables for data
data = None
X_train = None
X_test = None
y_train = None
y_test = None


def initialize_runtime_state() -> None:
    """Initialize model and preprocessors so prediction endpoints work on serverless cold starts."""
    global data, X_train, X_test, y_train, y_test

    try:
        if DATASET_PATH.exists():
            data = pd.read_csv(DATASET_PATH)
            X_train, X_test, y_train, y_test = preprocessor.preprocess(data)

            if MODEL_PATH.exists():
                model.load_model(str(MODEL_PATH))
            else:
                model.train(X_train, y_train)
                MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
                model.save_model(str(MODEL_PATH))
        else:
            # Fallback for first-time deploy if no dataset file is present.
            data = generator.generate_dataset(500)
            X_train, X_test, y_train, y_test = preprocessor.preprocess(data)
            model.train(X_train, y_train)
            MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
            model.save_model(str(MODEL_PATH))
    except Exception as initialization_error:
        # Keep app importable even if model bootstrap fails.
        print(f"Warning: runtime initialization failed: {initialization_error}")


PREDICTION_FIELDS = {
    'hours_per_day': (float, 1, 12),
    'num_appliances': (int, 2, 15),
    'appliance_type': (str, None, None),
    'previous_bill': (float, 500, 5000),
    'num_aircon': (int, 0, 5),
    'num_fans': (int, 0, 8),
    'high_power_usage': (int, 0, 1),
    'usage_time': (str, None, None),
    'household_size': (int, 1, 8),
    'energy_saving_appliances': (int, 0, 1),
}


def parse_prediction_payload(payload: dict):
    """Validate and normalize prediction inputs."""
    features = {}

    for field, (field_type, minimum, maximum) in PREDICTION_FIELDS.items():
        if field not in payload:
            return None, f'Missing required field: {field}'

        raw_value = payload.get(field)
        if raw_value is None or raw_value == '':
            return None, f'Field {field} cannot be empty'

        try:
            value = field_type(raw_value)
        except (TypeError, ValueError):
            return None, f'Invalid value for {field}'

        if minimum is not None and maximum is not None and not (minimum <= value <= maximum):
            return None, f'{field} must be between {minimum} and {maximum}'

        features[field] = value

    if features['appliance_type'] not in ['Fan', 'AC', 'TV', 'PC', 'Refrigerator']:
        return None, 'Invalid appliance type'

    if features['usage_time'] not in ['Day', 'Night', 'Whole Day']:
        return None, 'Invalid usage time'

    return features, None


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/api/generate-data', methods=['POST'])
def generate_data():
    """Generate synthetic dataset."""
    try:
        global data, X_train, X_test, y_train, y_test
        
        num_samples = request.json.get('num_samples', 500)
        
        # Generate data
        data = generator.generate_dataset(num_samples)
        X_train, X_test, y_train, y_test = preprocessor.preprocess(data)
        
        return jsonify({
            'success': True,
            'message': f'Dataset generated with {num_samples} samples',
            'dataset_shape': data.shape,
            'train_shape': X_train.shape,
            'test_shape': X_test.shape,
            'target_distribution': data['electricity_consumption'].value_counts().to_dict()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/train-model', methods=['POST'])
def train_model_api():
    """Train the model."""
    try:
        if X_train is None:
            return jsonify({
                'success': False,
                'error': 'Data not prepared. Generate data first.'
            }), 400
        
        results = model.train(X_train, y_train)
        
        return jsonify({
            'success': True,
            'message': 'Model trained successfully',
            'train_accuracy': float(results['train_accuracy'])
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/evaluate-model', methods=['POST'])
def evaluate_model_api():
    """Evaluate the model."""
    try:
        if not model.is_trained:
            return jsonify({
                'success': False,
                'error': 'Model not trained. Train the model first.'
            }), 400
        
        results = model.evaluate(X_test, y_test)
        
        return jsonify({
            'success': True,
            'accuracy': float(results['accuracy']),
            'precision': float(results['precision']),
            'recall': float(results['recall']),
            'f1_score': float(results['f1_score']),
            'confusion_matrix': results['confusion_matrix'].tolist()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/predict', methods=['POST'])
def predict():
    """Make prediction for user input."""
    try:
        if not model.is_trained:
            return jsonify({
                'success': False,
                'error': 'Model not trained. Please train the model first.'
            }), 400
        
        payload = request.json or {}
        features_input, error_message = parse_prediction_payload(payload)
        if error_message:
            return jsonify({'success': False, 'error': error_message}), 400
        
        # Create DataFrame and preprocess
        input_df = pd.DataFrame([features_input])
        features_scaled = preprocessor.transform(input_df)
        
        # Make prediction
        pred_result = model.predict_single(features_scaled)
        
        # Get recommendations
        recs = recommendations_engine.generate_recommendations(
            prediction=pred_result['prediction_code'],
            confidence=pred_result['confidence'],
            feature_values=features_input
        )
        
        return jsonify({
            'success': True,
            'prediction': pred_result['prediction'],
            'confidence': float(pred_result['confidence']),
            'probability_normal': float(pred_result['probability_normal']),
            'probability_high': float(pred_result['probability_high']),
            'recommendations': recs
        })
    
    except ValueError as e:
        return jsonify({'success': False, 'error': f'Invalid input: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/model-info', methods=['GET'])
def model_info():
    """Get model information."""
    try:
        info = model.get_model_info()
        return jsonify({'success': True, 'model_info': info})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/recommendations', methods=['GET'])
def get_all_recommendations():
    """Get all available recommendations."""
    try:
        recs = recommendations_engine.get_all_recommendations()
        return jsonify({'success': True, 'recommendations': recs})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500


initialize_runtime_state()


if __name__ == '__main__':
    app.run(debug=True, port=5000)
