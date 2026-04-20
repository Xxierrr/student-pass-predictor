"""
Student Pass/Fail Prediction Model Training Script
This script generates training data, trains a Logistic Regression model,
and saves it for use in the Streamlit application.
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib


def generate_training_data(n_samples=500):
    """
    Generate synthetic training data for student pass/fail prediction.
    
    Args:
        n_samples (int): Number of samples to generate
        
    Returns:
        pd.DataFrame: DataFrame with study_hours and pass_fail columns
    """
    np.random.seed(42)
    
    # Generate study hours (0 to 10 hours)
    study_hours = np.random.uniform(0, 10, n_samples)
    
    # Create probability of passing based on study hours
    # More study hours = higher probability of passing
    pass_probability = 1 / (1 + np.exp(-(study_hours - 5)))
    
    # Add some randomness to make it realistic
    pass_probability = np.clip(pass_probability + np.random.normal(0, 0.1, n_samples), 0, 1)
    
    # Generate pass/fail labels (1 = Pass, 0 = Fail)
    pass_fail = (pass_probability > 0.5).astype(int)
    
    # Create DataFrame
    data = pd.DataFrame({
        'study_hours': study_hours,
        'pass_fail': pass_fail
    })
    
    return data


def train_model(data):
    """
    Train a Logistic Regression model on the provided data.
    
    Args:
        data (pd.DataFrame): Training data with features and labels
        
    Returns:
        LogisticRegression: Trained model
    """
    # Prepare features and labels
    X = data[['study_hours']].values
    y = data['pass_fail'].values
    
    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Initialize and train the model
    model = LogisticRegression(random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate the model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print("=" * 50)
    print("MODEL TRAINING COMPLETE")
    print("=" * 50)
    print(f"\nModel Accuracy: {accuracy * 100:.2f}%\n")
    print("Classification Report:")
    print(classification_report(y_test, y_pred, target_names=['Fail', 'Pass']))
    
    return model


def save_model(model, filename='model.pkl'):
    """
    Save the trained model to a file.
    
    Args:
        model: Trained model object
        filename (str): Name of the file to save the model
    """
    joblib.dump(model, filename)
    print(f"\n✅ Model saved successfully as '{filename}'")


def main():
    """
    Main function to orchestrate data generation, model training, and saving.
    """
    print("🚀 Starting model training process...\n")
    
    # Step 1: Generate training data
    print("📊 Generating training data...")
    data = generate_training_data(n_samples=500)
    print(f"✅ Generated {len(data)} training samples\n")
    
    # Display sample data
    print("Sample data:")
    print(data.head(10))
    print(f"\nPass rate: {(data['pass_fail'].sum() / len(data)) * 100:.2f}%\n")
    
    # Step 2: Train the model
    print("🤖 Training Logistic Regression model...")
    model = train_model(data)
    
    # Step 3: Save the model
    save_model(model)
    
    print("\n" + "=" * 50)
    print("✨ All done! You can now run the Streamlit app.")
    print("=" * 50)


if __name__ == "__main__":
    main()
