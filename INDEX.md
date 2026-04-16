# 📋 Smart Electricity Usage Risk Predictor - Project Index

**Course:** Intelligent Systems  
**Approach:** Logistic Regression (Supervised Learning - Binary Classification)  
**Status:** ✅ Complete & Production Ready  
**Version:** 1.0.0

---

## 🚀 Quick Start (Choose One)

### Option 1: Web Interface (Recommended for First-Time Users)
```bash
pip install -r requirements.txt
python flask_app.py
# Then open: http://localhost:5000
```

### Option 2: Command-Line Interface
```bash
pip install -r requirements.txt
python main.py
# Interactive menu appears
```

### Option 3: Complete Training Demo
```bash
pip install -r requirements.txt
python train_model.py
# Shows full workflow with output
```

---

## 📁 Project Structure

```
smart_electricity_predictor/
│
├─ 🎯 STARTING POINTS:
│  ├─ main.py ........................ CLI interface (interactive menu)
│  ├─ flask_app.py .................. Web app (http://localhost:5000)
│  └─ train_model.py ................ Training demo (complete workflow)
│
├─ 📚 DOCUMENTATION (Read These):
│  ├─ README.md ..................... Comprehensive guide (start here!)
│  ├─ QUICKSTART.md ................. 1-minute setup guide
│  ├─ FEATURES.md ................... Detailed feature documentation
│  ├─ REFERENCE.md .................. Code reference & examples
│  └─ PROJECT_SUMMARY.md ............ This project summary
│
├─ 🧠 ML MODULES (src/):
│  ├─ src/data_generator.py ......... Generate synthetic datasets
│  ├─ src/preprocessing.py .......... Data preparation & scaling
│  ├─ src/model.py .................. Logistic Regression model
│  ├─ src/recommendations.py ........ Energy-saving recommendations
│  └─ src/__init__.py ............... Package initialization
│
├─ 🌐 WEB INTERFACE:
│  ├─ templates/index.html .......... Web UI (modern, responsive)
│  └─ flask_app.py .................. Flask backend
│
├─ ⚙️ CONFIGURATION:
│  ├─ requirements.txt .............. Python dependencies
│  └─ .gitignore .................... Git ignore patterns
│
├─ 💾 DATA & MODELS (Auto-created):
│  ├─ data/ ......................... Saved datasets
│  └─ models/ ....................... Trained models
│
└─ 📄 INDEX FILES:
   ├─ This file ..................... Project index
   └─ PROJECT_SUMMARY.md ............ Complete delivery summary
```

---

## 📖 Documentation Guide

| File | Purpose | Audience | Read Time |
|------|---------|----------|-----------|
| **README.md** | Comprehensive guide with examples | Everyone | 20 min |
| **QUICKSTART.md** | Get started in 1 minute | Beginners | 3 min |
| **FEATURES.md** | Detailed feature documentation | Advanced users | 15 min |
| **REFERENCE.md** | Code reference & API docs | Developers | 10 min |
| **PROJECT_SUMMARY.md** | Full delivery checklist | Instructors | 5 min |

---

## 🎯 What This Project Delivers

### ✅ Core Requirements (All Met)
- Binary classification: Normal vs High consumption
- 10 input features for comprehensive analysis
- Logistic Regression model with scikit-learn
- Data preprocessing (encoding, scaling, split)
- Model training, evaluation, and persistence
- User interface (CLI + Flask web app)
- Prediction with confidence scores
- Rule-based recommendation system
- Clean, modular, well-documented code
- Multiple predictions capability

### ✨ Bonus Features
- Complete training demo script
- Two UI options
- Comprehensive error handling
- Model information display
- Batch prediction capability
- Web UI with real-time results
- Professional documentation

---

## 🔧 Features Overview

### Data Generation
- **File:** `src/data_generator.py`
- Create 500+ realistic synthetic samples
- Reproducible with random seed
- Save/load datasets as CSV

### Data Preprocessing
- **File:** `src/preprocessing.py`
- Label encoding for categorical features
- StandardScaler normalization
- 80-20 train-test split (stratified)
- Consistent transformation for new data

### Machine Learning Model
- **File:** `src/model.py`
- Logistic Regression (LBFGS solver)
- Training and evaluation
- Single and batch predictions
- Probability estimates
- Model persistence (save/load)

### Recommendation System
- **File:** `src/recommendations.py`
- 5 recommendation categories
- 20+ energy-saving tips
- Personalized insights
- Severity levels (HIGH/MEDIUM/NORMAL)

### CLI Interface
- **File:** `main.py`
- Interactive menu-driven interface
- Generate, train, evaluate, predict
- Save/load models
- Display model information

### Web Interface
- **File:** `flask_app.py` + `templates/index.html`
- Modern, responsive design
- Real-time prediction
- Professional visualizations
- Works on desktop & mobile

---

## 💻 Usage Examples

### Example 1: CLI (Terminal)
```bash
$ python main.py
# Menu:
# 1. Generate and prepare new dataset
# 2. Train the model
# 3. Evaluate model performance
# 4. Make predictions (interactive mode)
# ...
```

### Example 2: Web App
```bash
$ python flask_app.py
# Open: http://localhost:5000
# Click buttons, fill forms, get predictions
```

### Example 3: Python Code
```python
from src.model import ElectricityUsageModel
from src.preprocessing import DataPreprocessor

# Load preprocessor and model
prep = DataPreprocessor()
model = ElectricityUsageModel()
model.load_model('models/electricity_model.pkl')

# Make prediction
result = model.predict_single(X_scaled)
print(result['prediction'])  # "Normal Consumption"
print(result['confidence'])  # 89.30%
```

### Example 4: Training Demo
```bash
$ python train_model.py
# Complete workflow with detailed output
# - Generate 500 samples
# - Preprocess features
# - Train model
# - Evaluate performance
# - Make sample predictions
# - Save model
```

---

## 📊 Model Performance

Expected Results (typical):
- **Training Accuracy:** 75-85%
- **Test Accuracy:** 70-82%
- **Precision:** 72-80%
- **Recall:** 70-80%
- **F1-Score:** 72-82%

---

## 🎓 Key Input Features

The system accepts these 10 features:

1. **hours_per_day** (1-12): Daily electricity usage hours
2. **num_appliances** (2-15): Number of appliances
3. **appliance_type**: Fan, AC, TV, PC, Refrigerator
4. **previous_bill** ($500-$5000): Previous month billing
5. **num_aircon** (0-5): AC units in home
6. **num_fans** (0-8): Number of fans
7. **high_power_usage** (0/1): Yes or No
8. **usage_time**: Day, Night, or Whole Day
9. **household_size** (1-8): Family members
10. **energy_saving_appliances** (0/1): Yes or No

---

## 🎯 Output

### Prediction Result
```
Prediction: Normal Consumption (or High Electricity Consumption)
Confidence: 92.30%
Probability Normal: 92.30%
Probability High: 7.70%
```

### Recommendations (for High Consumption)
```
⚠️ HIGH CONSUMPTION ALERT

Priority Actions:
🔴 IMMEDIATE: Reduce AC usage
🔴 IMMEDIATE: Unplug unused devices
🟡 SHORT-TERM: Install energy-saving appliances

Specific Insights:
❄️ Multiple AC units (3) in use - limit
⚡ High-power appliances detected - avoid simultaneous use
🔄 No energy-saving appliances - upgrade recommended

Energy-Saving Tips:
📚 AC Usage Optimization
  → Set thermostat to 24-26°C
  → Use only during off-peak hours
  → Clean filters monthly
  → Install window shades
```

---

## 🚀 Getting Started (5 Minutes)

### Step 1: Install Dependencies
```bash
cd smart_electricity_predictor
pip install -r requirements.txt
```

### Step 2: Choose Your Interface

**For Web (Easiest):**
```bash
python flask_app.py
# Open http://localhost:5000
```

**For CLI:**
```bash
python main.py
# Follow menu prompts
```

**For Demo:**
```bash
python train_model.py
# Watch complete workflow
```

### Step 3: Make Predictions
- Generate data
- Train model
- Enter electricity usage details
- Get prediction + recommendations

---

## 📚 File Purpose Reference

| File | Lines | Purpose |
|------|-------|---------|
| main.py | 400+ | CLI interface |
| flask_app.py | 250+ | Web API backend |
| train_model.py | 350+ | Training demo |
| src/data_generator.py | 300+ | Synthetic data |
| src/preprocessing.py | 300+ | Data preparation |
| src/model.py | 300+ | ML model |
| src/recommendations.py | 400+ | Recommendations |
| templates/index.html | 600+ | Web UI |
| README.md | 800+ | Full documentation |
| REFERENCE.md | 400+ | Code reference |

---

## 🔍 Troubleshooting

| Issue | Solution |
|-------|----------|
| ImportError | Run: `pip install -r requirements.txt` |
| Model not found | Train first: `python train_model.py` |
| Port 5000 in use | Change port in flask_app.py |
| Low accuracy | Use more samples or tune parameters |

See **README.md** for detailed troubleshooting.

---

## 🎓 Educational Value

This project teaches:
- ✅ Logistic Regression fundamentals
- ✅ Data preprocessing & feature engineering
- ✅ Supervised learning workflow
- ✅ Model evaluation & metrics
- ✅ Python best practices
- ✅ Web application development
- ✅ Software architecture & design patterns
- ✅ Documentation & code quality

---

## 📞 Support Resources

1. **README.md** - Comprehensive guide (start here!)
2. **QUICKSTART.md** - Quick setup guide
3. **FEATURES.md** - Feature details
4. **REFERENCE.md** - Code examples
5. **Code Comments** - Inline documentation
6. **Module Docstrings** - Function documentation

---

## ✅ Verification Checklist

- [x] Logistic Regression implementation ✅
- [x] All 10 features supported ✅
- [x] Synthetic dataset generation ✅
- [x] Data preprocessing ✅
- [x] Model training & evaluation ✅
- [x] CLI interface ✅
- [x] Web interface ✅
- [x] Recommendation system ✅
- [x] Model persistence ✅
- [x] Comprehensive documentation ✅
- [x] Error handling ✅
- [x] Code quality ✅

---

## 🎯 Next Steps

1. Read **README.md** for comprehensive understanding
2. Run **python train_model.py** to see full demo
3. Try **python main.py** for interactive CLI
4. Try **python flask_app.py** for web interface
5. Explore source code in **src/** directory
6. Modify and experiment for your needs
7. Deploy to production when ready

---

## 📝 Project Info

- **Version:** 1.0.0
- **Status:** Complete & Production Ready ✅
- **Code Lines:** 3,000+
- **Documentation:** 2,000+ lines
- **Files:** 20+
- **Modules:** 5
- **Classes:** 5
- **Functions:** 50+

---

## 🎉 Ready to Get Started?

```bash
# Choose one and run:
python train_model.py    # See everything in action
python main.py           # Interactive menu
python flask_app.py      # Web interface
```

**Happy predicting!** ⚡

---

*For complete documentation, see [README.md](README.md)*  
*For quick reference, see [REFERENCE.md](REFERENCE.md)*  
*For delivery checklist, see [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)*
