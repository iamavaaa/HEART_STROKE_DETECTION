import pickle
import pandas as pd
import numpy as np

# Load models
with open('heart_model.pkl', 'rb') as f:
    heart_model = pickle.load(f)

with open('stroke_model.pkl', 'rb') as f:
    stroke_model = pickle.load(f)

print("Models loaded successfully.")

# Create dummy input based on training script preprocessing
# We need to know the expected columns. The best way is to check the model's feature_names_in_ if available,
# or replicate the preprocessing. 

try:
    print(f"Heart Model Features: {heart_model.n_features_in_}")
    print(f"Stroke Model Features: {stroke_model.n_features_in_}")
    
    # Generate dummy data for heart model
    # We'll just create a random array of the correct shape
    X_heart_dummy = np.random.rand(1, heart_model.n_features_in_)
    pred_heart = heart_model.predict(X_heart_dummy)
    print(f"Heart Model Prediction: {pred_heart}")

    # Generate dummy data for stroke model
    X_stroke_dummy = np.random.rand(1, stroke_model.n_features_in_)
    pred_stroke = stroke_model.predict(X_stroke_dummy)
    print(f"Stroke Model Prediction: {pred_stroke}")

except Exception as e:
    print(f"Verification failed: {e}")
