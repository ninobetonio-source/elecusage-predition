"""
Training Script - Complete Example
Demonstrates the full workflow of generating data, training, and making predictions.
Run this script to see the complete system in action!
"""

import sys
import os
import pandas as pd

from src.data_generator import SyntheticDataGenerator
from src.preprocessing import DataPreprocessor
from src.model import ElectricityUsageModel
from src.recommendations import RecommendationEngine


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def main():
    """Main training workflow."""
    
    print_section("SMART ELECTRICITY USAGE RISK PREDICTOR - TRAINING SCRIPT")
    
    # ============================================================
    # 1. DATA GENERATION
    # ============================================================
    print_section("STEP 1: GENERATING SYNTHETIC DATASET")
    
    generator = SyntheticDataGenerator(random_state=42)
    dataset = generator.generate_dataset(num_samples=500)
    
    print(f"\n✅ Dataset generated successfully!")
    print(f"   Shape: {dataset.shape}")
    print(f"   Features: {list(dataset.columns[:-1])}")
    print(f"\nFirst 5 samples:")
    print(dataset.head())
    print(f"\nTarget variable distribution:")
    print(dataset['electricity_consumption'].value_counts())
    print(f"   Normal: {dataset[dataset['electricity_consumption']==0].shape[0]} samples")
    print(f"   High: {dataset[dataset['electricity_consumption']==1].shape[0]} samples")
    
    # Save the dataset
    os.makedirs('data', exist_ok=True)
    generator.save_dataset(dataset, 'data/electricity_data.csv')
    
    # ============================================================
    # 2. DATA PREPROCESSING
    # ============================================================
    print_section("STEP 2: DATA PREPROCESSING")
    
    preprocessor = DataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess(
        dataset, 
        test_size=0.2, 
        random_state=42
    )
    
    print(f"\n✅ Data preprocessed successfully!")
    print(f"   Training set shape: {X_train.shape}")
    print(f"   Test set shape: {X_test.shape}")
    print(f"\n   Training target distribution:")
    print(f"      Normal: {sum(y_train == 0)} samples")
    print(f"      High: {sum(y_train == 1)} samples")
    print(f"\n   Test target distribution:")
    print(f"      Normal: {sum(y_test == 0)} samples")
    print(f"      High: {sum(y_test == 1)} samples")
    print(f"\n   Feature names: {preprocessor.get_feature_names()}")
    
    # ============================================================
    # 3. MODEL TRAINING
    # ============================================================
    print_section("STEP 3: MODEL TRAINING")
    
    model = ElectricityUsageModel(random_state=42)
    train_results = model.train(X_train, y_train)
    
    print(f"\n✅ Model trained successfully!")
    print(f"   Training Accuracy: {train_results['train_accuracy']:.4f} ({train_results['train_accuracy']*100:.2f}%)")
    
    # ============================================================
    # 4. MODEL EVALUATION
    # ============================================================
    print_section("STEP 4: MODEL EVALUATION")
    
    eval_results = model.evaluate(X_test, y_test)
    
    print(f"\n✅ Model evaluated on test set!")
    print(f"   Accuracy: {eval_results['accuracy']:.4f} ({eval_results['accuracy']*100:.2f}%)")
    print(f"   Precision: {eval_results['precision']:.4f} ({eval_results['precision']*100:.2f}%)")
    print(f"   Recall: {eval_results['recall']:.4f} ({eval_results['recall']*100:.2f}%)")
    print(f"   F1-Score: {eval_results['f1_score']:.4f} ({eval_results['f1_score']*100:.2f}%)")
    print(f"\nConfusion Matrix:")
    print(f"   {eval_results['confusion_matrix']}")
    print(f"\nClassification Report:")
    print(eval_results['classification_report'])
    
    # ============================================================
    # 5. SAMPLE PREDICTIONS
    # ============================================================
    print_section("STEP 5: SAMPLE PREDICTIONS")
    
    recommendations_engine = RecommendationEngine()
    
    # Prediction 1: Normal Consumption
    print("\n📊 SAMPLE 1: Normal Consumption Scenario")
    print("-" * 70)
    sample1 = X_test[0:1]
    pred1 = model.predict_single(sample1)
    
    print(f"Prediction: {pred1['prediction']}")
    print(f"Confidence: {pred1['confidence']:.2f}%")
    print(f"Probability - Normal: {pred1['probability_normal']:.2f}%")
    print(f"Probability - High: {pred1['probability_high']:.2f}%")
    
    recs1 = recommendations_engine.generate_recommendations(
        pred1['prediction_code'],
        pred1['confidence']
    )
    print(f"\nRecommendation Status: {recs1['status']}")
    print(f"Message: {recs1['message']}")
    
    # Prediction 2: High Consumption
    print("\n" + "-" * 70)
    print("\n📊 SAMPLE 2: High Consumption Scenario")
    print("-" * 70)
    
    # Create a custom high consumption sample
    high_consumption_features = {
        'hours_per_day': 10.0,
        'num_appliances': 12,
        'appliance_type': 'AC',
        'previous_bill': 4500,
        'num_aircon': 4,
        'num_fans': 6,
        'high_power_usage': 1,
        'usage_time': 'Whole Day',
        'household_size': 6,
        'energy_saving_appliances': 0
    }
    
    high_consumption_df = pd.DataFrame([high_consumption_features])
    high_consumption_scaled = preprocessor.transform(high_consumption_df)
    pred2 = model.predict_single(high_consumption_scaled)
    
    print(f"Input Features: {high_consumption_features}")
    print(f"\nPrediction: {pred2['prediction']}")
    print(f"Confidence: {pred2['confidence']:.2f}%")
    print(f"Probability - Normal: {pred2['probability_normal']:.2f}%")
    print(f"Probability - High: {pred2['probability_high']:.2f}%")
    
    recs2 = recommendations_engine.generate_recommendations(
        pred2['prediction_code'],
        pred2['confidence'],
        high_consumption_features
    )
    print(f"\nRecommendation Status: {recs2['status']}")
    print(f"Message: {recs2['message']}")
    
    if 'priority_actions' in recs2:
        print("\nPriority Actions:")
        for action in recs2['priority_actions'][:3]:
            print(f"  {action}")
    
    if 'specific_insights' in recs2:
        print("\nSpecific Insights:")
        for insight in recs2['specific_insights']:
            print(f"  {insight}")
    
    # ============================================================
    # 6. MODEL PERSISTENCE
    # ============================================================
    print_section("STEP 6: MODEL PERSISTENCE")
    
    os.makedirs('models', exist_ok=True)
    model.save_model('models/electricity_model.pkl')
    print("\n✅ Model saved successfully!")
    
    # Test loading the model
    model_loaded = ElectricityUsageModel()
    model_loaded.load_model('models/electricity_model.pkl')
    print("✅ Model loaded successfully!")
    
    # Make prediction with loaded model
    pred_loaded = model_loaded.predict_single(X_test[0:1])
    print(f"\nPrediction with loaded model: {pred_loaded['prediction']}")
    print(f"Confidence: {pred_loaded['confidence']:.2f}%")
    
    # ============================================================
    # SUMMARY
    # ============================================================
    print_section("TRAINING COMPLETE - SUMMARY")
    
    print(f"""
✅ All steps completed successfully!

📊 Dataset:
   - Total samples: {dataset.shape[0]}
   - Features: {dataset.shape[1] - 1}
   - Training samples: {X_train.shape[0]}
   - Test samples: {X_test.shape[0]}

🤖 Model Performance:
   - Training Accuracy: {train_results['train_accuracy']*100:.2f}%
   - Test Accuracy: {eval_results['accuracy']*100:.2f}%
   - Precision: {eval_results['precision']*100:.2f}%
   - Recall: {eval_results['recall']*100:.2f}%
   - F1-Score: {eval_results['f1_score']*100:.2f}%

💾 Model Persistence:
   - Saved to: models/electricity_model.pkl
   - Successfully loaded and tested

📁 Generated Files:
   - data/electricity_data.csv
   - models/electricity_model.pkl

🎯 Next Steps:
   1. Run main.py for interactive CLI interface
   2. Run flask_app.py for web interface
   3. Explore the code in src/ for educational value
   4. Try different parameters and datasets

📚 For more information, see README.md
    """)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
