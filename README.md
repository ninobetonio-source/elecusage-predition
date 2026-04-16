# 🌟 Smart Electricity Usage Risk Predictor

## 📚 Project Overview

This is a complete **Intelligent Systems** project that demonstrates **Logistic Regression** (Supervised Learning - Classification) to predict electricity consumption patterns and provide actionable energy-saving recommendations.

### Key Features

- ✅ **Binary Classification**: Predicts "Normal Consumption" vs "High Electricity Consumption"
- ✅ **10 Input Features**: Hours/day, Appliances, Type, Bill, AC units, Fans, High Power Usage, Usage Time, Household Size, Energy-Saving Appliances
- ✅ **Data Preprocessing**: Label encoding, feature scaling, train-test split
- ✅ **Model Training**: Logistic Regression with scikit-learn
- ✅ **Model Evaluation**: Accuracy, Precision, Recall, F1-Score, Confusion Matrix
- ✅ **Multiple Interfaces**: CLI and Flask Web Application
- ✅ **Intelligent Recommendations**: Rule-based system for energy-saving tips
- ✅ **Model Persistence**: Save/Load trained models using joblib
- ✅ **Modular Architecture**: Clean, reusable, educational code

---

## 📂 Project Structure

```
smart_electricity_predictor/
├── main.py                          # CLI interface
├── flask_app.py                     # Flask web application
├── requirements.txt                 # Python dependencies
│
├── src/
│   ├── __init__.py
│   ├── data_generator.py           # Synthetic dataset generation
│   ├── preprocessing.py            # Data preprocessing & encoding
│   ├── model.py                    # Logistic Regression model
│   └── recommendations.py          # Energy-saving recommendations
│
├── templates/
│   └── index.html                  # Flask web UI
│
├── data/                           # Datasets (generated or provided)
│   └── electricity_data.csv        # Sample dataset
│
├── models/                         # Trained models
│   └── electricity_model.pkl       # Saved model
│
└── README.md                       # This file

```

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
cd smart_electricity_predictor
pip install -r requirements.txt
```

### Dependencies Include:

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning library (Logistic Regression)
- **Flask**: Web framework for the UI
- **joblib**: Model serialization

---

## 🎯 Usage Guide

### Option A: Command-Line Interface (CLI)

The CLI interface provides an interactive menu-driven experience.

#### Run the CLI:

```bash
python main.py
```

**Menu Options:**

1. **Generate and prepare new dataset** - Creates synthetic electricity usage data
2. **Train the model** - Trains Logistic Regression model on prepared data
3. **Evaluate model performance** - Evaluates accuracy, precision, recall, etc.
4. **Make predictions (interactive mode)** - Input user data and get predictions with recommendations
5. **Load existing model and make predictions** - Load a saved model and make predictions
6. **Save trained model** - Save the trained model to disk
7. **View model information** - Display model coefficients and parameters
8. **About the system** - Show project information
9. **Exit** - Close the application

**Example Workflow:**

```
1. Generate and prepare new dataset (500 samples)
2. Train the model
3. Evaluate model performance
4. Make predictions (enter your electricity usage details)
5. Receive prediction and energy-saving recommendations
```

---

### Option B: Flask Web Application

The Flask interface provides a modern, user-friendly web interface.

#### Run the Flask App:

```bash
python flask_app.py
```

Then open your browser to: **http://localhost:5000**

**Web Interface Features:**

- **Setup & Training Panel**: Generate data, train model, evaluate performance
- **Prediction Panel**: Interactive form to enter electricity usage details
- **Real-time Results**: Prediction, confidence, probabilities, and recommendations
- **Responsive Design**: Works on desktop and mobile devices

### Option C: PHP Dashboard

If you want to use XAMPP / Apache, the repository also includes a PHP front end at the workspace root:

```text
index.php
```

This page renders the UI in PHP and proxies training and prediction requests to the Flask API on `http://127.0.0.1:5000`. Start the Flask app first, then open the PHP page through Apache, for example:

```text
http://localhost/intellisirgardson/
```

The PHP dashboard keeps the Python model unchanged and only replaces the web layer with a cleaner design.

---

## ▲ Deploy On Vercel (Flask App)

This project is pre-configured for Vercel deployment from the `smart_electricity_predictor` folder.

### 1. Install Vercel CLI

```bash
npm i -g vercel
```

### 2. Deploy from the project folder

```bash
cd smart_electricity_predictor
vercel
```

Use these answers when prompted:

- Set up and deploy: `Y`
- Which scope: choose your account/team
- Link to existing project: `N` (for first deploy)
- Project name: any name you want
- In which directory is your code located: `.`

For production deployment:

```bash
vercel --prod
```

### 3. Configure Python dependencies

Vercel automatically installs dependencies from `requirements.txt`.

### 4. Confirm routes

After deploy:

- App UI: `/`
- Prediction API: `/api/predict`
- Model info API: `/api/model-info`

### Important note about the PHP app

The root PHP + MySQL application in this repository (`index.php`, `dashboard.php`, etc.) is not directly runnable on Vercel's serverless runtime.

Recommended setup:

- Deploy `smart_electricity_predictor` (Flask) on Vercel.
- Deploy the PHP app on a PHP host (for example: Railway, Render, Hostinger, or any cPanel host).
- Point PHP requests to your Vercel Flask API URL.

---

## 📊 Input Features

The system accepts 10 features to make predictions:

| Feature                    | Type        | Range                         | Description                               |
| -------------------------- | ----------- | ----------------------------- | ----------------------------------------- |
| `hours_per_day`            | Float       | 1-12                          | Daily hours of electricity usage          |
| `num_appliances`           | Int         | 2-15                          | Total number of appliances                |
| `appliance_type`           | Categorical | Fan, AC, TV, PC, Refrigerator | Primary appliance in use                  |
| `previous_bill`            | Float       | $500-$5000                    | Previous month's electricity bill         |
| `num_aircon`               | Int         | 0-5                           | Number of air conditioning units          |
| `num_fans`                 | Int         | 0-8                           | Number of fans                            |
| `high_power_usage`         | Binary      | 0 (No), 1 (Yes)               | Whether high-power devices are used       |
| `usage_time`               | Categorical | Day, Night, Whole Day         | When electricity is used most             |
| `household_size`           | Int         | 1-8                           | Number of people in household             |
| `energy_saving_appliances` | Binary      | 0 (No), 1 (Yes)               | Whether energy-saving appliances are used |

---

## 🤖 Model Details

### Algorithm: Logistic Regression

- **Type**: Supervised Learning - Binary Classification
- **Solver**: LBFGS
- **Max Iterations**: 1000
- **Random State**: 42 (for reproducibility)

### Data Processing:

1. **Categorical Encoding**: LabelEncoder for categorical features
2. **Feature Scaling**: StandardScaler for normalization
3. **Train-Test Split**: 80-20 split with stratification
4. **Evaluation Metrics**:
   - Accuracy
   - Precision
   - Recall
   - F1-Score
   - Confusion Matrix

---

## 💡 Output Examples

### High Consumption Prediction:

```
┌──────────────────────────────────────────┐
│ PREDICTION RESULTS                       │
├──────────────────────────────────────────┤
│ Prediction: High Electricity Consumption │
│ Confidence: 85.50%                       │
│ Probability Normal: 14.50%               │
│ Probability High: 85.50%                 │
└──────────────────────────────────────────┘

RECOMMENDATIONS:
⚠️ HIGH CONSUMPTION ALERT

Priority Actions:
🔴 IMMEDIATE: Reduce AC usage on hot days
🔴 IMMEDIATE: Unplug unused devices
🟡 SHORT-TERM: Install energy-saving appliances

Energy-Saving Tips:
📚 AC Usage Optimization:
  → Set thermostat to 24-26°C
  → Use AC only during off-peak hours
  → Clean filters monthly

🔄 General Conservation:
  → Conduct home energy audit
  → Use smart thermostats
  → Monitor usage regularly
```

### Normal Consumption Prediction:

```
┌──────────────────────────────────────────┐
│ PREDICTION RESULTS                       │
├──────────────────────────────────────────┤
│ Prediction: Normal Consumption           │
│ Confidence: 92.30%                       │
│ Probability Normal: 92.30%               │
│ Probability High: 7.70%                  │
└──────────────────────────────────────────┘

RECOMMENDATIONS:
✅ NORMAL CONSUMPTION

Maintain Your Current Usage:
✅ Maintain your current energy usage patterns
💡 Implement general energy conservation tips
📱 Use smart meters to track consumption
```

---

## 🎓 Educational Value

This project is designed for students learning **Intelligent Systems** and demonstrates:

### 1. **Machine Learning Concepts**:

- Supervised learning vs unsupervised learning
- Classification vs regression
- Training, validation, and testing
- Model evaluation metrics

### 2. **Data Science Workflow**:

- Data generation and exploration
- Data preprocessing and feature engineering
- Model training and hyperparameter tuning
- Model evaluation and validation

### 3. **Software Engineering Best Practices**:

- Modular architecture
- Separation of concerns
- Code documentation and comments
- Error handling and validation
- Version control and reproducibility

### 4. **Real-World Application**:

- Energy conservation and sustainability
- Smart home automation
- Predictive analytics
- Rule-based recommendation systems

---

## 📈 Example Training Session

### Generate Data:

```python
from src.data_generator import SyntheticDataGenerator

generator = SyntheticDataGenerator(random_state=42)
dataset = generator.generate_dataset(num_samples=500)
print(dataset.head())
```

### Preprocess Data:

```python
from src.preprocessing import DataPreprocessor

preprocessor = DataPreprocessor()
X_train, X_test, y_train, y_test = preprocessor.preprocess(dataset)
```

### Train Model:

```python
from src.model import ElectricityUsageModel

model = ElectricityUsageModel()
results = model.train(X_train, y_train)
print(f"Training Accuracy: {results['train_accuracy']:.4f}")
```

### Evaluate Model:

```python
eval_results = model.evaluate(X_test, y_test)
print(f"Test Accuracy: {eval_results['accuracy']:.4f}")
```

### Make Predictions:

```python
pred_result = model.predict_single(X_test[0:1])
print(f"Prediction: {pred_result['prediction']}")
print(f"Confidence: {pred_result['confidence']:.2f}%")
```

### Save Model:

```python
model.save_model('models/electricity_model.pkl')
```

---

## 🔧 Module Documentation

### 1. **data_generator.py**

**Purpose**: Generate synthetic electricity usage dataset

**Key Classes**:

- `SyntheticDataGenerator`: Creates realistic synthetic data with target labels

**Key Methods**:

- `generate_dataset(num_samples)`: Generate synthetic data
- `save_dataset(df, filepath)`: Save dataset to CSV
- `load_dataset(filepath)`: Load dataset from CSV

---

### 2. **preprocessing.py**

**Purpose**: Preprocess and prepare data for model training

**Key Classes**:

- `DataPreprocessor`: Handles encoding, scaling, and splitting

**Key Methods**:

- `preprocess(df, target_column, test_size)`: Full preprocessing pipeline
- `transform(X)`: Transform new data using fitted encoders/scalers
- `get_feature_names()`: Get list of feature names

---

### 3. **model.py**

**Purpose**: Implement Logistic Regression model

**Key Classes**:

- `ElectricityUsageModel`: Logistic Regression wrapper

**Key Methods**:

- `train(X_train, y_train)`: Train the model
- `evaluate(X_test, y_test)`: Evaluate on test data
- `predict(X)`: Make predictions with probabilities
- `predict_single(X)`: Single prediction with details
- `save_model(filepath)`: Save model using joblib
- `load_model(filepath)`: Load saved model

---

### 4. **recommendations.py**

**Purpose**: Generate energy-saving recommendations

**Key Classes**:

- `RecommendationEngine`: Generate recommendations based on predictions

**Key Methods**:

- `generate_recommendations(prediction, confidence, feature_values)`: Main recommendation logic
- `get_all_recommendations()`: Get all recommendation categories
- `get_recommendation_category(category)`: Get specific category recommendations

---

## 📊 Expected Performance

### Typical Model Metrics:

- **Accuracy**: 75-85% (on test set)
- **Precision**: 70-80%
- **Recall**: 70-80%
- **F1-Score**: 72-82%

_Note: Performance depends on dataset quality, feature engineering, and hyperparameter tuning._

---

## 🐛 Troubleshooting

### Issue: ImportError for modules

**Solution**: Ensure you're in the correct directory and have installed all dependencies:

```bash
pip install -r requirements.txt
```

### Issue: Model file not found

**Solution**: Make sure you've trained and saved the model before trying to load it:

```bash
1. Run main.py
2. Generate data and train model
3. Save the model
4. Then load it in later sessions
```

### Issue: Flask app won't start

**Solution**: Check if port 5000 is in use:

```bash
# Use a different port
python -c "from flask_app import app; app.run(port=5001)"
```

### Issue: Low model accuracy

**Solution**: Try these approaches:

1. Increase dataset size (more samples)
2. Adjust feature values in data generation
3. Tune hyperparameters in model
4. Check data quality and preprocessing

---

## 🚀 Advanced Features

### 1. **Hyperparameter Tuning**

Modify in `src/model.py`:

```python
self.model = LogisticRegression(
    random_state=random_state,
    max_iter=2000,  # Increase iterations
    solver='lbfgs',
    C=0.1,  # Add regularization
    class_weight='balanced'  # Handle class imbalance
)
```

### 2. **Cross-Validation**

Add in `src/model.py`:

```python
from sklearn.model_selection import cross_val_score
cv_scores = cross_val_score(self.model, X_train, y_train, cv=5)
```

### 3. **Feature Importance**

View in `src/model.py`:

```python
feature_importance = pd.DataFrame({
    'feature': self.preprocessor.get_feature_names(),
    'coefficient': self.model.model.coef_[0]
})
```

---

## 📝 License

This project is provided for educational purposes as part of the Intelligent Systems course.

---

## 👥 Author

**Intelligent Systems Course Project**

- Version: 1.0.0
- Date: 2024-2025
- Course: Intelligent Systems

---

## 📞 Support

For issues or questions:

1. Check the troubleshooting section
2. Review the code comments
3. Consult module documentation
4. Test with example datasets

---

## 🙏 Acknowledgments

This project uses:

- **scikit-learn**: Machine learning library
- **pandas & numpy**: Data processing
- **Flask**: Web framework
- **joblib**: Model serialization

---

**Happy predicting! ⚡**
