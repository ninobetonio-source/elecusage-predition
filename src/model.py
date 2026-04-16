"""
Machine Learning Model Module
Implements Logistic Regression for electricity usage classification.
"""

import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from typing import Tuple


class ElectricityUsageModel:
    """Logistic Regression model for electricity consumption prediction."""
    
    def __init__(self, random_state: int = 42):
        """
        Initialize the model.
        
        Args:
            random_state: Random seed for reproducibility
        """
        self.model = LogisticRegression(
            random_state=random_state,
            max_iter=1000,
            solver='lbfgs'
        )
        self.is_trained = False
    
    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> dict:
        """
        Train the Logistic Regression model.
        
        Args:
            X_train: Training features
            y_train: Training labels
            
        Returns:
            Dictionary with training metrics
        """
        # Train the model
        self.model.fit(X_train, y_train)
        self.is_trained = True
        
        # Get training predictions
        y_pred_train = self.model.predict(X_train)
        train_accuracy = accuracy_score(y_train, y_pred_train)
        
        return {
            'train_accuracy': train_accuracy,
            'message': 'Model trained successfully'
        }
    
    def evaluate(self, X_test: np.ndarray, y_test: np.ndarray) -> dict:
        """
        Evaluate the model on test data.
        
        Args:
            X_test: Test features
            y_test: Test labels
            
        Returns:
            Dictionary with evaluation metrics
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before evaluation")
        
        # Get predictions
        y_pred = self.model.predict(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        conf_matrix = confusion_matrix(y_test, y_pred)
        
        # Calculate precision, recall, f1
        report = classification_report(y_test, y_pred, output_dict=True)
        
        return {
            'accuracy': accuracy,
            'confusion_matrix': conf_matrix,
            'precision': report['1']['precision'],
            'recall': report['1']['recall'],
            'f1_score': report['1']['f1-score'],
            'classification_report': classification_report(y_test, y_pred)
        }
    
    def predict(self, X: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """
        Make predictions on new data.
        
        Args:
            X: Features to predict
            
        Returns:
            Tuple of (predictions, probabilities)
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        predictions = self.model.predict(X)
        probabilities = self.model.predict_proba(X)
        
        return predictions, probabilities
    
    def predict_single(self, X: np.ndarray) -> dict:
        """
        Make a single prediction with detailed information.
        
        Args:
            X: Single sample features (1D array or 2D array with 1 row)
            
        Returns:
            Dictionary with prediction details
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        # Ensure X is 2D
        if X.ndim == 1:
            X = X.reshape(1, -1)
        
        prediction = self.model.predict(X)[0]
        probabilities = self.model.predict_proba(X)[0]
        
        # Map prediction to label
        label = "High Electricity Consumption" if prediction == 1 else "Normal Consumption"
        
        # Get confidence for the predicted class
        confidence = max(probabilities) * 100
        
        return {
            'prediction': label,
            'prediction_code': prediction,
            'confidence': confidence,
            'probability_normal': probabilities[0] * 100,
            'probability_high': probabilities[1] * 100
        }
    
    def save_model(self, filepath: str) -> None:
        """
        Save trained model to file using joblib.
        
        Args:
            filepath: Path to save the model
        """
        if not self.is_trained:
            raise ValueError("Cannot save untrained model")
        
        joblib.dump(self.model, filepath)
        print(f"Model saved to {filepath}")
    
    def load_model(self, filepath: str) -> None:
        """
        Load trained model from file.
        
        Args:
            filepath: Path to load the model from
        """
        self.model = joblib.load(filepath)
        self.is_trained = True
        print(f"Model loaded from {filepath}")
    
    def get_model_info(self) -> dict:
        """
        Get information about the model.
        
        Returns:
            Dictionary with model information
        """
        if not self.is_trained:
            return {'status': 'not trained'}
        
        return {
            'status': 'trained',
            'model_type': 'LogisticRegression',
            'coefficients': self.model.coef_[0].tolist(),
            'intercept': self.model.intercept_[0],
            'classes': self.model.classes_.tolist()
        }


if __name__ == "__main__":
    # Example usage
    try:
        from .data_generator import SyntheticDataGenerator
        from .preprocessing import DataPreprocessor
    except ImportError:
        from data_generator import SyntheticDataGenerator
        from preprocessing import DataPreprocessor
    
    # Generate data
    generator = SyntheticDataGenerator()
    dataset = generator.generate_dataset(500)
    
    # Preprocess data
    preprocessor = DataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess(dataset)
    
    # Train model
    model = ElectricityUsageModel()
    train_results = model.train(X_train, y_train)
    print(f"Training Results: {train_results}")
    
    # Evaluate model
    eval_results = model.evaluate(X_test, y_test)
    print(f"\nModel Accuracy: {eval_results['accuracy']:.4f}")
    print(f"Confusion Matrix:\n{eval_results['confusion_matrix']}")
    print(f"\nClassification Report:\n{eval_results['classification_report']}")
    
    # Make a prediction
    sample = X_test[0:1]
    result = model.predict_single(sample)
    print(f"\nSample Prediction: {result}")
    
    # Save model
    model.save_model('models/electricity_model.pkl')
