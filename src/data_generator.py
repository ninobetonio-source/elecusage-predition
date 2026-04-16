"""
Data Generator Module
Generates synthetic electricity usage dataset for training the model.
"""

import pandas as pd
import numpy as np
from typing import Tuple


class SyntheticDataGenerator:
    """Generate synthetic electricity usage data."""
    
    def __init__(self, random_state: int = 42):
        """
        Initialize the data generator.
        
        Args:
            random_state: Random seed for reproducibility
        """
        self.random_state = random_state
        np.random.seed(random_state)
    
    def generate_dataset(self, num_samples: int = 500) -> pd.DataFrame:
        """
        Generate synthetic electricity usage dataset.
        
        Args:
            num_samples: Number of samples to generate
            
        Returns:
            DataFrame with synthetic data
        """
        # Set random seed for reproducibility
        np.random.seed(self.random_state)
        
        # Generate features
        data = {
            'hours_per_day': np.random.uniform(1, 12, num_samples),
            'num_appliances': np.random.randint(2, 15, num_samples),
            'appliance_type': np.random.choice(
                ['Fan', 'AC', 'TV', 'PC', 'Refrigerator'], 
                num_samples
            ),
            'previous_bill': np.random.uniform(500, 5000, num_samples),
            'num_aircon': np.random.randint(0, 5, num_samples),
            'num_fans': np.random.randint(0, 8, num_samples),
            'high_power_usage': np.random.randint(0, 2, num_samples),
            'usage_time': np.random.choice(
                ['Day', 'Night', 'Whole Day'], 
                num_samples
            ),
            'household_size': np.random.randint(1, 8, num_samples),
            'energy_saving_appliances': np.random.randint(0, 2, num_samples),
        }
        
        df = pd.DataFrame(data)
        
        # Generate target variable based on features and rules
        # High electricity consumption if:
        # - Many appliances, high power usage, many AC units, or large household
        # - Low energy-saving appliances
        df['electricity_consumption'] = self._generate_target(df)
        
        return df
    
    def _generate_target(self, df: pd.DataFrame) -> np.ndarray:
        """
        Generate target variable based on feature patterns.
        
        Args:
            df: DataFrame with features
            
        Returns:
            Target labels (0: Normal, 1: High Consumption)
        """
        target = np.zeros(len(df), dtype=int)
        
        # Rule-based logic for generating realistic labels
        high_consumption_score = (
            (df['hours_per_day'] > 6) * 0.2 +
            (df['num_appliances'] > 10) * 0.2 +
            (df['num_aircon'] > 2) * 0.2 +
            (df['previous_bill'] > 3000) * 0.2 +
            (df['high_power_usage'] == 1) * 0.2 +
            (df['usage_time'] == 'Whole Day') * 0.15 +
            (df['energy_saving_appliances'] == 0) * 0.15 +
            (df['household_size'] > 5) * 0.1
        )
        
        # Convert score to binary classification (0.5 threshold)
        target = (high_consumption_score > 0.5).astype(int)
        
        return target
    
    def save_dataset(self, df: pd.DataFrame, filepath: str) -> None:
        """
        Save dataset to CSV file.
        
        Args:
            df: DataFrame to save
            filepath: Path to save the CSV file
        """
        df.to_csv(filepath, index=False)
        print(f"Dataset saved to {filepath}")
    
    def load_dataset(self, filepath: str) -> pd.DataFrame:
        """
        Load dataset from CSV file.
        
        Args:
            filepath: Path to the CSV file
            
        Returns:
            Loaded DataFrame
        """
        df = pd.read_csv(filepath)
        print(f"Dataset loaded from {filepath}")
        return df


if __name__ == "__main__":
    # Example usage
    generator = SyntheticDataGenerator(random_state=42)
    dataset = generator.generate_dataset(num_samples=500)
    
    print("Generated Dataset:")
    print(dataset.head(10))
    print(f"\nShape: {dataset.shape}")
    print(f"\nData types:\n{dataset.dtypes}")
    print(f"\nTarget distribution:\n{dataset['electricity_consumption'].value_counts()}")
    
    # Save the dataset
    generator.save_dataset(dataset, 'data/electricity_data.csv')
