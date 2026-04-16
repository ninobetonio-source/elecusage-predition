"""
QUICK REFERENCE GUIDE
Smart Electricity Usage Risk Predictor

Common commands, workflows, and code snippets
"""

# ============================================================================
# INSTALLATION
# ============================================================================

# Install dependencies
pip install -r requirements.txt

# Or install individually
pip install pandas numpy scikit-learn joblib flask


# ============================================================================
# RUNNING THE PROJECT
# ============================================================================

# Option 1: Full Training Demo (Recommended for first time)
python train_model.py
# Complete workflow with output and metrics

# Option 2: Interactive CLI Menu
python main.py
# Menu-driven interface for all operations

# Option 3: Web Interface
python flask_app.py
# Access at http://localhost:5000


# ============================================================================
# PYTHON CODE EXAMPLES
# ============================================================================

# --- Example 1: Basic Training ---
from src.data_generator import SyntheticDataGenerator
from src.preprocessing import DataPreprocessor
from src.model import ElectricityUsageModel

# Generate data
gen = SyntheticDataGenerator()
data = gen.generate_dataset(500)

# Preprocess
prep = DataPreprocessor()
X_train, X_test, y_train, y_test = prep.preprocess(data)

# Train
model = ElectricityUsageModel()
model.train(X_train, y_train)

# Evaluate
results = model.evaluate(X_test, y_test)
print(f"Accuracy: {results['accuracy']:.4f}")


# --- Example 2: Make Predictions ---
import pandas as pd

# Create input data
input_data = pd.DataFrame([{
    'hours_per_day': 8,
    'num_appliances': 10,
    'appliance_type': 'AC',
    'previous_bill': 2500,
    'num_aircon': 2,
    'num_fans': 3,
    'high_power_usage': 0,
    'usage_time': 'Whole Day',
    'household_size': 5,
    'energy_saving_appliances': 1
}])

# Scale input
input_scaled = prep.transform(input_data)

# Get prediction
result = model.predict_single(input_scaled)
print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']:.2f}%")


# --- Example 3: Get Recommendations ---
from src.recommendations import RecommendationEngine

engine = RecommendationEngine()
recs = engine.generate_recommendations(
    prediction=1,
    confidence=85,
    feature_values=input_data.iloc[0].to_dict()
)

print(recs['status'])
for action in recs.get('priority_actions', []):
    print(f"  {action}")


# --- Example 4: Save and Load Model ---

# Save
model.save_model('models/electricity_model.pkl')

# Load
loaded_model = ElectricityUsageModel()
loaded_model.load_model('models/electricity_model.pkl')

# Use loaded model
pred = loaded_model.predict_single(input_scaled)


# --- Example 5: Load Existing Dataset ---
data = pd.read_csv('data/electricity_data.csv')

# Preprocess
preprocessor = DataPreprocessor()
X_train, X_test, y_train, y_test = preprocessor.preprocess(data)


# ============================================================================
# COMMON WORKFLOWS
# ============================================================================

# Workflow 1: Train from Scratch
print("1. Generating data...")
gen = SyntheticDataGenerator()
data = gen.generate_dataset(500)

print("2. Preprocessing...")
prep = DataPreprocessor()
X_train, X_test, y_train, y_test = prep.preprocess(data)

print("3. Training model...")
model = ElectricityUsageModel()
model.train(X_train, y_train)

print("4. Evaluating...")
results = model.evaluate(X_test, y_test)
print(f"Accuracy: {results['accuracy']*100:.2f}%")

print("5. Saving model...")
model.save_model('models/electricity_model.pkl')


# Workflow 2: Use Existing Model
print("Loading model...")
model = ElectricityUsageModel()
model.load_model('models/electricity_model.pkl')

print("Loading preprocessor...")
prep = DataPreprocessor()
# Need to load or recreate preprocessor encoders/scalers

print("Making prediction...")
predictions, probabilities = model.predict(X_test)
print(f"Predictions: {predictions}")


# Workflow 3: One-time Prediction
input_df = pd.DataFrame([{
    'hours_per_day': 6,
    'num_appliances': 8,
    'appliance_type': 'AC',
    'previous_bill': 2000,
    'num_aircon': 1,
    'num_fans': 2,
    'high_power_usage': 0,
    'usage_time': 'Day',
    'household_size': 4,
    'energy_saving_appliances': 1
}])

model = ElectricityUsageModel()
model.load_model('models/electricity_model.pkl')
result = model.predict_single(X_scaled)  # after preprocessing
print(f"Result: {result['prediction']}")


# ============================================================================
# MODULE USAGE REFERENCE
# ============================================================================

# --- data_generator.py ---
from src.data_generator import SyntheticDataGenerator

gen = SyntheticDataGenerator(random_state=42)
df = gen.generate_dataset(num_samples=500)
gen.save_dataset(df, 'path/to/file.csv')
df = gen.load_dataset('path/to/file.csv')


# --- preprocessing.py ---
from src.preprocessing import DataPreprocessor

prep = DataPreprocessor()
X_train, X_test, y_train, y_test = prep.preprocess(df)
X_scaled = prep.transform(new_data)
features = prep.get_feature_names()
encoders = prep.get_encoders()
scaler = prep.get_scaler()


# --- model.py ---
from src.model import ElectricityUsageModel

model = ElectricityUsageModel(random_state=42)
results = model.train(X_train, y_train)
eval_results = model.evaluate(X_test, y_test)
preds, probs = model.predict(X)
single_pred = model.predict_single(X)  # Shape (1, n_features)
model.save_model('path/to/model.pkl')
model.load_model('path/to/model.pkl')
info = model.get_model_info()


# --- recommendations.py ---
from src.recommendations import RecommendationEngine

engine = RecommendationEngine()
recs = engine.generate_recommendations(pred, confidence, features_dict)
all_recs = engine.get_all_recommendations()
category = engine.get_recommendation_category('ac')


# ============================================================================
# API ENDPOINTS (Flask)
# ============================================================================

# Start Flask app
python flask_app.py

# Endpoints:
POST /api/generate-data
  Input: {"num_samples": 500}
  Output: {"success": true, "message": "...", "dataset_shape": [...]}

POST /api/train-model
  Input: {}
  Output: {"success": true, "train_accuracy": 0.82}

POST /api/evaluate-model
  Input: {}
  Output: {"success": true, "accuracy": 0.80, "precision": 0.78, ...}

POST /api/predict
  Input: {
    "hours_per_day": 8,
    "num_appliances": 10,
    "appliance_type": "AC",
    "previous_bill": 2500,
    "num_aircon": 2,
    "num_fans": 3,
    "high_power_usage": 0,
    "usage_time": "Whole Day",
    "household_size": 5,
    "energy_saving_appliances": 1
  }
  Output: {
    "success": true,
    "prediction": "Normal Consumption",
    "confidence": 92.30,
    "probability_normal": 92.30,
    "probability_high": 7.70,
    "recommendations": {...}
  }

GET /api/model-info
  Output: {"success": true, "model_info": {...}}

GET /api/recommendations
  Output: {"success": true, "recommendations": {...}}


# ============================================================================
# CLI MENU OPTIONS
# ============================================================================

python main.py

Menu options:
1 - Generate and prepare new dataset
2 - Train the model
3 - Evaluate model performance
4 - Make predictions (interactive mode)
5 - Load existing model and make predictions
6 - Save trained model
7 - View model information
8 - About the system
9 - Exit

# For option 4 (predictions), enter:
hours_per_day: 8
num_appliances: 10
appliance_type: AC
previous_bill: 2500
num_aircon: 2
num_fans: 3
high_power_usage: 0
usage_time: Whole Day
household_size: 5
energy_saving_appliances: 1


# ============================================================================
# DIRECTORY STRUCTURE GUIDE
# ============================================================================

smart_electricity_predictor/
├── main.py              # Start here for CLI
├── flask_app.py         # Start here for Web UI
├── train_model.py       # Start here for demo
│
├── src/
│   ├── data_generator.py       # Generate synthetic data
│   ├── preprocessing.py        # Preprocess & prepare data
│   ├── model.py                # Train & evaluate model
│   └── recommendations.py      # Recommender system
│
├── templates/
│   └── index.html              # Web interface
│
├── data/
│   └── electricity_data.csv    # Generated/saved datasets
│
├── models/
│   └── electricity_model.pkl   # Trained models
│
├── requirements.txt            # Dependencies
├── README.md                   # Full documentation
├── QUICKSTART.md               # Quick start
├── FEATURES.md                 # Feature list
└── REFERENCE.md                # This file


# ============================================================================
# TROUBLESHOOTING
# ============================================================================

Problem: ModuleNotFoundError
Solution: 
  - Ensure you're in correct directory: cd smart_electricity_predictor
  - Install dependencies: pip install -r requirements.txt

Problem: Model not found error
Solution:
  - Train model first or check path is correct
  - Ensure models/ directory exists
  - Default path: models/electricity_model.pkl

Problem: Port 5000 already in use
Solution:
  - Modify flask_app.py last line: app.run(port=5001)
  - Or kill existing process using port 5000

Problem: Low model accuracy
Solution:
  - Increase training data size
  - Tune hyperparameters in src/model.py
  - Add more features to input
  - Check data quality

Problem: Prediction error with web interface
Solution:
  - Ensure model is trained first
  - Check all form fields are filled
  - Verify input values are in valid ranges
  - Check browser console for errors

Problem: Dependencies installation fails
Solution:
  - Update pip: pip install --upgrade pip
  - Try installing one by one:
    * pip install pandas==2.0.3
    * pip install numpy==1.24.3
    * etc.


# ============================================================================
# PERFORMANCE TIPS
# ============================================================================

1. Faster Training:
   - Reduce num_samples in data generation
   - Use faster solver='saga' in model.py

2. Smaller Memory:
   - Generate smaller datasets (100-300 samples)
   - Use data generators for streaming

3. Better Accuracy:
   - Generate more training data
   - Use cross-validation
   - Try different random seeds
   - Tune regularization parameter C

4. Web Interface Speed:
   - Close other browser tabs
   - Reduce dataset size
   - Cache model in memory


# ============================================================================
# EXAMPLE OUTPUTS
# ============================================================================

--- CLI Example ---
$ python main.py

================================================================================
   Welcome to Smart Electricity Usage Risk Predictor
================================================================================

================================================================================
   SMART ELECTRICITY USAGE RISK PREDICTOR
================================================================================

1. Generate and prepare new dataset
2. Train the model
3. Evaluate model performance
4. Make predictions (interactive mode)
...
Enter your choice (1-9): 1


--- Web Interface Example ---
Browser: http://localhost:5000
- Clean, professional interface
- Real-time results
- Interactive forms
- Beautiful visualizations


--- Training Script Example ---
$ python train_model.py

......================================================================
  STEP 1: GENERATING SYNTHETIC DATASET
======================================================================

✅ Dataset generated successfully!
   Shape: (500, 11)
   Features: ['hours_per_day', 'num_appliances', ...]

...


# ============================================================================
# QUICK DEBUGGING
# ============================================================================

# Check Python version
python --version  # Should be 3.8+

# Check installed packages
pip list

# Check specific package
pip show scikit-learn

# Verify scikit-learn installation
python -c "import sklearn; print(sklearn.__version__)"

# Test imports
python -c "
from src.data_generator import SyntheticDataGenerator
from src.preprocessing import DataPreprocessor
from src.model import ElectricityUsageModel
from src.recommendations import RecommendationEngine
print('All imports successful!')
"


# ============================================================================
# NEXT STEPS
# ============================================================================

1. Read QUICKSTART.md for 1-minute setup
2. Run python train_model.py for complete demo
3. Try python main.py for interactive CLI
4. Run python flask_app.py for web interface
5. Explore src/ files to understand code
6. Modify and experiment with parameters
7. Create your own dataset and test
8. Deploy to production if needed


# ============================================================================

**End of Quick Reference**

Need more help? Check README.md or FEATURES.md
"""

# This file can also be imported as a module for quick reference
print(__doc__)
