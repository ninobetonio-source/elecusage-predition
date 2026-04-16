"""
Smart Electricity Usage Risk Predictor - CLI Interface
Main command-line interface for model training and predictions.
"""

import os
import pandas as pd

from src.data_generator import SyntheticDataGenerator
from src.preprocessing import DataPreprocessor
from src.model import ElectricityUsageModel
from src.recommendations import RecommendationEngine


class CLIInterface:
    """Command-line interface for electricity consumption prediction system."""
    
    def __init__(self):
        """Initialize the CLI interface."""
        self.generator = SyntheticDataGenerator()
        self.preprocessor = DataPreprocessor()
        self.model = ElectricityUsageModel()
        self.recommendations = RecommendationEngine()
        self.data = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
    
    def display_menu(self):
        """Display the main menu."""
        print("\n" + "=" * 70)
        print("   SMART ELECTRICITY USAGE RISK PREDICTOR")
        print("=" * 70)
        print("\n1. Generate and prepare new dataset")
        print("2. Train the model")
        print("3. Evaluate model performance")
        print("4. Make predictions (interactive mode)")
        print("5. Load existing model and make predictions")
        print("6. Save trained model")
        print("7. View model information")
        print("8. About the system")
        print("9. Exit")
        print("\n" + "-" * 70)

    def _prompt_float(self, label: str, minimum: float, maximum: float, default: float) -> float:
        """Prompt for a numeric float within a range."""
        while True:
            raw_value = input(f"  {label} ({minimum}-{maximum}) [default: {default}]: ").strip()
            if not raw_value:
                return float(default)

            try:
                value = float(raw_value)
            except ValueError:
                print("❌ Please enter a valid number.")
                continue

            if minimum <= value <= maximum:
                return value

            print(f"❌ Value must be between {minimum} and {maximum}.")

    def _prompt_int(self, label: str, minimum: int, maximum: int, default: int) -> int:
        """Prompt for a numeric integer within a range."""
        while True:
            raw_value = input(f"  {label} ({minimum}-{maximum}) [default: {default}]: ").strip()
            if not raw_value:
                return int(default)

            try:
                value = int(raw_value)
            except ValueError:
                print("❌ Please enter a valid whole number.")
                continue

            if minimum <= value <= maximum:
                return value

            print(f"❌ Value must be between {minimum} and {maximum}.")

    def _prompt_choice(self, label: str, choices: list[str], default: str) -> str:
        """Prompt for a categorical choice from a predefined list."""
        normalized_choices = {choice.lower(): choice for choice in choices}

        while True:
            raw_value = input(f"  {label} ({'/'.join(choices)}) [default: {default}]: ").strip()
            if not raw_value:
                return default

            selected = normalized_choices.get(raw_value.lower())
            if selected:
                return selected

            print(f"❌ Please choose one of: {', '.join(choices)}.")

    def _collect_feature_inputs(self) -> dict:
        """Collect validated electricity usage inputs."""
        print("\nEnter the 10 required electricity usage inputs:")

        return {
            'hours_per_day': self._prompt_float('Hours per day', 1, 12, 6),
            'num_appliances': self._prompt_int('Number of appliances', 2, 15, 5),
            'appliance_type': self._prompt_choice('Appliance type', ['Fan', 'AC', 'TV', 'PC', 'Refrigerator'], 'AC'),
            'previous_bill': self._prompt_float('Previous bill ($)', 500, 5000, 2000),
            'num_aircon': self._prompt_int('Number of AC units', 0, 5, 1),
            'num_fans': self._prompt_int('Number of fans', 0, 8, 2),
            'high_power_usage': self._prompt_choice('High power usage', ['0', '1'], '0'),
            'usage_time': self._prompt_choice('Usage time', ['Day', 'Night', 'Whole Day'], 'Day'),
            'household_size': self._prompt_int('Household size', 1, 8, 4),
            'energy_saving_appliances': self._prompt_choice('Energy-saving appliances', ['0', '1'], '1'),
        }
    
    def generate_and_prepare_data(self):
        """Generate synthetic dataset and prepare for training."""
        print("\n📊 Generating synthetic dataset...")
        
        try:
            num_samples = input("Enter number of samples to generate (default: 500): ").strip()
            num_samples = int(num_samples) if num_samples else 500
            
            # Generate data
            self.data = self.generator.generate_dataset(num_samples)
            print(f"✅ Dataset generated with {num_samples} samples")
            
            # Display dataset info
            print(f"\nDataset Summary:")
            print(f"  Shape: {self.data.shape}")
            print(f"  Features: {', '.join(self.data.columns[:-1])}")
            print(f"  Target distribution:\n{self.data['electricity_consumption'].value_counts()}")
            
            # Preprocess data
            print("\n🔄 Preprocessing data...")
            self.X_train, self.X_test, self.y_train, self.y_test = \
                self.preprocessor.preprocess(self.data)
            
            print(f"✅ Data preprocessed successfully")
            print(f"  Training set: {self.X_train.shape}")
            print(f"  Test set: {self.X_test.shape}")
            
            # Save dataset
            save_choice = input("\nSave dataset to CSV? (y/n): ").strip().lower()
            if save_choice == 'y':
                self.generator.save_dataset(self.data, 'data/electricity_data.csv')
        
        except ValueError as e:
            print(f"❌ Error: Invalid input. {e}")
    
    def train_model(self):
        """Train the logistic regression model."""
        if self.X_train is None:
            print("❌ Error: Data not prepared. Please generate data first.")
            return
        
        print("\n🤖 Training Logistic Regression Model...")
        try:
            results = self.model.train(self.X_train, self.y_train)
            print(f"✅ Model trained successfully")
            print(f"  Training Accuracy: {results['train_accuracy']:.4f}")
        except Exception as e:
            print(f"❌ Error during training: {e}")
    
    def evaluate_model(self):
        """Evaluate model on test set."""
        if not self.model.is_trained:
            print("❌ Error: Model not trained. Please train the model first.")
            return
        
        print("\n📈 Evaluating Model Performance...")
        try:
            results = self.model.evaluate(self.X_test, self.y_test)
            
            print(f"✅ Model Evaluation Results:")
            print(f"  Accuracy: {results['accuracy']:.4f} ({results['accuracy']*100:.2f}%)")
            print(f"  Precision: {results['precision']:.4f}")
            print(f"  Recall: {results['recall']:.4f}")
            print(f"  F1-Score: {results['f1_score']:.4f}")
            print(f"\nConfusion Matrix:")
            print(f"  {results['confusion_matrix']}")
            print(f"\nDetailed Classification Report:")
            print(results['classification_report'])
        except Exception as e:
            print(f"❌ Error during evaluation: {e}")
    
    def interactive_prediction(self):
        """Make predictions with user input."""
        if not self.model.is_trained:
            print("❌ Error: Model not trained. Please train the model first.")
            return
        
        print("\n💡 Interactive Prediction Mode")
        print("-" * 70)
        
        while True:
            try:
                print("\nEnter electricity usage details or press Enter to continue. Type 'quit' at any prompt to exit.")
                first_prompt = input("Press Enter to continue or type 'quit' to exit: ").strip().lower()
                if first_prompt == 'quit':
                    break
                
                features_input = self._collect_feature_inputs()
                features_input['high_power_usage'] = int(features_input['high_power_usage'])
                features_input['energy_saving_appliances'] = int(features_input['energy_saving_appliances'])
                
                # Create DataFrame for preprocessing
                input_df = pd.DataFrame([features_input])
                features_scaled = self.preprocessor.transform(input_df)
                
                # Make prediction
                result = self.model.predict_single(features_scaled)
                
                # Display prediction results
                self._display_prediction_results(result, features_input)
                
                # Generate recommendations
                recommendations = self.recommendations.generate_recommendations(
                    prediction=result['prediction_code'],
                    confidence=result['confidence'],
                    feature_values=features_input
                )
                
                self._display_recommendations(recommendations)
                
            except ValueError:
                print("❌ Invalid input. Please enter the data in correct format.")
            except Exception as e:
                print(f"❌ Error: {e}")
    
    def load_and_predict(self):
        """Load existing model and make predictions."""
        model_path = 'models/electricity_model.pkl'
        
        if not os.path.exists(model_path):
            print(f"❌ Error: Model file not found at {model_path}")
            return
        
        try:
            print("\n📂 Loading model...")
            self.model.load_model(model_path)
            print("✅ Model loaded successfully")
            
            # Proceed to interactive prediction
            self.interactive_prediction()
        
        except Exception as e:
            print(f"❌ Error loading model: {e}")
    
    def save_model(self):
        """Save the trained model."""
        if not self.model.is_trained:
            print("❌ Error: Model not trained. Please train the model first.")
            return
        
        try:
            os.makedirs('models', exist_ok=True)
            self.model.save_model('models/electricity_model.pkl')
            print("✅ Model saved successfully to models/electricity_model.pkl")
        except Exception as e:
            print(f"❌ Error saving model: {e}")
    
    def display_model_info(self):
        """Display model information."""
        info = self.model.get_model_info()
        
        if info['status'] == 'not trained':
            print("❌ Model not trained yet")
        else:
            print("\n📋 Model Information:")
            print(f"  Status: {info['status'].upper()}")
            print(f"  Type: {info['model_type']}")
            print(f"  Intercept: {info['intercept']:.6f}")
            print(f"  Number of coefficients: {len(info['coefficients'])}")
            print(f"  Classes: {info['classes']}")
    
    def display_about(self):
        """Display about information."""
        print("\n" + "=" * 70)
        print("   SMART ELECTRICITY USAGE RISK PREDICTOR")
        print("   Intelligent Systems Project - Logistic Regression")
        print("=" * 70)
        print("\nProject Overview:")
        print("""
This system uses Logistic Regression (Supervised Learning - Classification)
to predict electricity consumption patterns and provide energy-saving recommendations.

Features:
    ✓ Classification: Normal Consumption vs High Electricity Consumption
    ✓ 10 Required Input Features: Hours/day, Appliances, Type, Bill, AC units, Fans, etc.
  ✓ Data Preprocessing: Encoding & Scaling
  ✓ Model Training & Evaluation
  ✓ Interactive Predictions
  ✓ Energy-Saving Recommendations
  ✓ Model Persistence (Save/Load)

Technology Stack:
  • Python, Pandas, NumPy
  • Scikit-learn (Logistic Regression)
  • Joblib (Model Serialization)
  • Flask (Web Interface)

Author: Intelligent Systems Course
Version: 1.0.0
        """)
        print("=" * 70)
    
    def _display_prediction_results(self, result: dict, features: dict):
        """Display prediction results in formatted way."""
        print("\n" + "=" * 70)
        print("   PREDICTION RESULTS")
        print("=" * 70)
        print(f"\n📊 Prediction: {result['prediction']}")
        print(f"   Confidence: {result['confidence']:.2f}%")
        print(f"\n📈 Probability Breakdown:")
        print(f"   Normal Consumption: {result['probability_normal']:.2f}%")
        print(f"   High Consumption: {result['probability_high']:.2f}%")
    
    def _display_recommendations(self, recommendations: dict):
        """Display recommendations in formatted way."""
        print("\n" + "=" * 70)
        print("   ENERGY-SAVING RECOMMENDATIONS")
        print("=" * 70)
        
        print(f"\n🎯 Status: {recommendations['status']}")
        print(f"💬 Message: {recommendations['message']}")
        
        if 'severity' in recommendations:
            print(f"⚠️  Severity: {recommendations['severity']}")
        
        if 'priority_actions' in recommendations:
            print(f"\n⚡ Priority Actions:")
            for action in recommendations['priority_actions']:
                print(f"   {action}")
        
        if 'specific_insights' in recommendations:
            print(f"\n🔍 Specific Insights:")
            for insight in recommendations['specific_insights']:
                print(f"   {insight}")
        
        if 'suggestions' in recommendations:
            print(f"\n✅ Suggestions:")
            for suggestion in recommendations['suggestions']:
                print(f"   {suggestion}")
        
        # Display category recommendations
        if 'recommendations_by_category' in recommendations:
            print(f"\n📚 Recommendations by Category:")
            for category, content in recommendations['recommendations_by_category'].items():
                print(f"\n   {content['title']}:")
                for i, tip in enumerate(content['tips'][:3], 1):  # Show first 3 tips
                    print(f"     {i}. {tip}")
                print(f"     ... and more")
    
    def run(self):
        """Main loop for CLI interface."""
        print("\n" + "=" * 70)
        print("   Welcome to Smart Electricity Usage Risk Predictor")
        print("=" * 70)
        
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-9): ").strip()
            
            if choice == '1':
                self.generate_and_prepare_data()
            elif choice == '2':
                self.train_model()
            elif choice == '3':
                self.evaluate_model()
            elif choice == '4':
                self.interactive_prediction()
            elif choice == '5':
                self.load_and_predict()
            elif choice == '6':
                self.save_model()
            elif choice == '7':
                self.display_model_info()
            elif choice == '8':
                self.display_about()
            elif choice == '9':
                print("\n👋 Thank you for using Smart Electricity Usage Predictor!")
                print("   Goodbye!\n")
                break
            else:
                print("❌ Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    cli = CLIInterface()
    cli.run()
