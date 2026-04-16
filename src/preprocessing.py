"""
Data Preprocessing Module
Handles encoding, scaling, and train-test splitting.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from typing import Tuple, List


class DataPreprocessor:
    """Preprocess and prepare data for model training."""
    
    def __init__(self):
        """Initialize the preprocessor."""
        self.label_encoders = {}
        self.scaler = StandardScaler()
        self.feature_names = None
    
    def preprocess(self, df: pd.DataFrame, target_column: str = 'electricity_consumption',
                   test_size: float = 0.2, random_state: int = 42) -> Tuple:
        """
        Preprocess data: encode categorical features, scale numerical features, split data.
        
        Args:
            df: Input DataFrame
            target_column: Name of target column
            test_size: Proportion of test set
            random_state: Random seed for reproducibility
            
        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        # Create a copy to avoid modifying original
        df_processed = df.copy()
        
        # Separate features and target
        X = df_processed.drop(columns=[target_column])
        y = df_processed[target_column]
        
        # Store feature names for later use
        self.feature_names = X.columns.tolist()
        
        # Encode categorical variables
        X = self._encode_categorical(X)
        
        # Scale numerical features
        X = self._scale_features(X)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state, stratify=y
        )
        
        return X_train, X_test, y_train, y_test
    
    def _encode_categorical(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Encode categorical variables using LabelEncoder.
        
        Args:
            X: Features DataFrame
            
        Returns:
            DataFrame with encoded categorical features
        """
        X_encoded = X.copy()
        
        # Identify categorical columns
        categorical_cols = X_encoded.select_dtypes(include=['object']).columns
        
        # Encode each categorical column
        for col in categorical_cols:
            if col not in self.label_encoders:
                # Fit the encoder during training
                self.label_encoders[col] = LabelEncoder()
                X_encoded[col] = self.label_encoders[col].fit_transform(X_encoded[col])
            else:
                # Use existing encoder during testing
                X_encoded[col] = self.label_encoders[col].transform(X_encoded[col])
        
        return X_encoded
    
    def _scale_features(self, X: pd.DataFrame) -> np.ndarray:
        """
        Scale numerical features using StandardScaler.
        
        Args:
            X: Features DataFrame
            
        Returns:
            Scaled features as numpy array
        """
        # Fit scaler on training data if not fitted
        if not hasattr(self.scaler, 'mean_'):
            X_scaled = self.scaler.fit_transform(X)
        else:
            X_scaled = self.scaler.transform(X)
        
        return X_scaled
    
    def transform(self, X: pd.DataFrame) -> np.ndarray:
        """
        Transform new data using fitted encoders and scaler.
        
        Args:
            X: Features DataFrame
            
        Returns:
            Transformed features as numpy array
        """
        X_transformed = X.copy()
        
        # Encode categorical features
        for col in self.label_encoders.keys():
            if col in X_transformed.columns:
                X_transformed[col] = self.label_encoders[col].transform(X_transformed[col])
        
        # Scale features
        X_scaled = self.scaler.transform(X_transformed)
        
        return X_scaled
    
    def get_feature_names(self) -> List[str]:
        """
        Get the list of feature names.
        
        Returns:
            List of feature names
        """
        return self.feature_names
    
    def get_encoders(self) -> dict:
        """
        Get the label encoders dictionary.
        
        Returns:
            Dictionary of label encoders
        """
        return self.label_encoders
    
    def get_scaler(self):
        """
        Get the scaler object.
        
        Returns:
            StandardScaler object
        """
        return self.scaler


if __name__ == "__main__":
    # Example usage
    try:
        from .data_generator import SyntheticDataGenerator
    except ImportError:
        from data_generator import SyntheticDataGenerator
    
    generator = SyntheticDataGenerator()
    dataset = generator.generate_dataset(500)
    
    preprocessor = DataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess(dataset)
    
    print(f"Training set shape: {X_train.shape}")
    print(f"Test set shape: {X_test.shape}")
    print(f"Training target distribution:\n{pd.Series(y_train).value_counts()}")
    print(f"Test target distribution:\n{pd.Series(y_test).value_counts()}")
    print(f"\nFeature names: {preprocessor.get_feature_names()}")
