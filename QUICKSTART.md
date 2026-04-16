# Quick Start Guide

## 🚀 Get Started in 1 Minute

### Installation
```bash
# Navigate to project directory
cd smart_electricity_predictor

# Install dependencies
pip install -r requirements.txt
```

### Quick Test - Option A: CLI (Terminal)
```bash
# Run the complete training and prediction workflow
python train_model.py

# Or use interactive menu
python main.py
```

**Menu:**
1. Generate and prepare new dataset
2. Train the model
3. Evaluate model performance
4. Make predictions

### Quick Test - Option B: Web Interface
```bash
# Start Flask app
python flask_app.py

# Open browser: http://localhost:5000
```

**Steps:**
1. Click "Generate Data"
2. Click "Train Model"
3. Click "Evaluate Model"
4. Fill prediction form and click "Predict Now"

---

## 📊 What You'll See

### Model Accuracy (Expected)
- **Training Accuracy**: ~75-85%
- **Test Accuracy**: ~70-82%
- **Precision**: ~72-80%
- **Recall**: ~70-80%

### Prediction Example
```
Input: Hours=8, AC=2, Household=4, Bill=$2500, ...
Output: 
  ✅ Normal Consumption (92% confidence)
  
Recommendations:
  - Maintain current usage patterns
  - Continue energy conservation
  - Monitor bills regularly
```

---

## 🎓 Learn From Code

### Simple Example
```python
from src.data_generator import SyntheticDataGenerator
from src.preprocessing import DataPreprocessor
from src.model import ElectricityUsageModel

# 1. Generate data
generator = SyntheticDataGenerator()
data = generator.generate_dataset(500)

# 2. Preprocess
preprocessor = DataPreprocessor()
X_train, X_test, y_train, y_test = preprocessor.preprocess(data)

# 3. Train
model = ElectricityUsageModel()
model.train(X_train, y_train)

# 4. Predict
result = model.predict_single(X_test[0:1])
print(result['prediction'])  # "Normal Consumption" or "High Electricity Consumption"
```

---

## 🔍 Project Structure at a Glance

```
smart_electricity_predictor/
├── 📄 main.py                    ← Run this for CLI
├── 📄 flask_app.py               ← Run this for Web UI
├── 📄 train_model.py             ← Run this for demo
├── 📁 src/                       ← Python modules
│   ├── data_generator.py         ← Generate data
│   ├── preprocessing.py          ← Prepare data
│   ├── model.py                  ← ML model
│   └── recommendations.py        ← Suggestions
├── 📁 templates/
│   └── index.html                ← Web interface
├── 📁 data/                      ← Datasets
├── 📁 models/                    ← Saved models
└── 📄 README.md                  ← Full documentation
```

---

## ⚡ Common Tasks

### Task 1: Train and Save Model
```bash
python train_model.py
# Model saved to: models/electricity_model.pkl
```

### Task 2: Load and Use Saved Model
```bash
python main.py
# Choose option 5: "Load existing model and make predictions"
```

### Task 3: Use as Web App
```bash
python flask_app.py
# Visit: http://localhost:5000
```

### Task 4: Access via Python Code
```python
from src.model import ElectricityUsageModel
model = ElectricityUsageModel()
model.load_model('models/electricity_model.pkl')
# Use model.predict_single() for predictions
```

---

## 🐛 Troubleshooting

**Q: ImportError when running?**
A: Make sure dependencies are installed: `pip install -r requirements.txt`

**Q: Model file not found?**
A: Train the model first: `python train_model.py`

**Q: Port 5000 already in use?**
A: Modify in flask_app.py: `app.run(port=5001)`

**Q: Low accuracy?**
A: Try more training data or adjust model parameters in src/model.py

---

## 📚 Key Features

✅ **10 Input Features** for comprehensive electricity analysis
✅ **Synthetic Data Generation** for testing without external data
✅ **Data Preprocessing** with encoding and scaling
✅ **Logistic Regression** for binary classification
✅ **Two Interfaces** - CLI and Web UI
✅ **Model Persistence** - Save and load trained models
✅ **Smart Recommendations** - Energy-saving tips based on prediction
✅ **Educational Code** - Well-commented for learning

---

## 🎯 30-Second Demo

```bash
# 1. Install (if not done)
pip install -r requirements.txt

# 2. Run training demo
python train_model.py

# Output: Complete workflow with predictions and recommendations!
```

---

**Ready? Start with: `python train_model.py` or `python main.py`** 🚀
