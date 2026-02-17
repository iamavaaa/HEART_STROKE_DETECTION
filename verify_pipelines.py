import pickle
import pandas as pd
import numpy as np

# Load pipelines
print("Loading pipelines...")
with open('heart_pipeline.pkl', 'rb') as f:
    heart_pipeline = pickle.load(f)

with open('stroke_pipeline.pkl', 'rb') as f:
    stroke_pipeline = pickle.load(f)

print("Pipelines loaded.")

# ==========================================
# TEST HEART PREDICTION
# ==========================================
# Input matching raw CSV format (minus target)
heart_input = pd.DataFrame([{
    'age': 65,
    'sex': 'Male',
    'chest_pain_type': 'Typical angina',
    'resting_blood_pressure': 140,
    'cholestoral': 250,
    'fasting_blood_sugar': 'Lower than 120 mg/ml',
    'rest_ecg': 'Normal',
    'Max_heart_rate': 150,
    'exercise_induced_angina': 'No',
    'oldpeak': 1.5,
    'slope': 'Flat',
    'vessels_colored_by_flourosopy': 'Zero',
    'thalassemia': 'Fixed Defect'
}])

try:
    # Predict probability
    # Output: [[prob_class_0, prob_class_1]]
    heart_prob = heart_pipeline.predict_proba(heart_input)
    print(f"\nHeart Risk Input:\n{heart_input.iloc[0].to_dict()}")
    print(f"Heart Risk Probability (Class 1): {heart_prob[0][1]:.4f}")
except Exception as e:
    print(f"Heart Prediction Failed: {e}")

# ==========================================
# TEST STROKE PREDICTION
# ==========================================
# Input matching raw CSV format
stroke_input = pd.DataFrame([{
    'gender': 'Male',
    'age': 67,
    'hypertension': 0,
    'heart_disease': 1,
    'ever_married': 'Yes',
    'work_type': 'Private',
    'Residence_type': 'Urban',
    'avg_glucose_level': 228.69,
    'bmi': 36.6, 
    'smoking_status': 'formerly smoked'
}])

# Note: In train.py, we manually converted bmi to numeric. 
# The Pipeline expects 'bmi' to be numeric (float or NaN).
# If input is already float (like 36.6), it's fine.
# If input comes as string "36.6", we might need to convert. 
# Let's test providing it as a string to see robustness, or just assume backend cleans it.
# I'll stick to float here as that's what a JSON API would likely parse to.

try:
    stroke_prob = stroke_pipeline.predict_proba(stroke_input)
    print(f"\nStroke Risk Input:\n{stroke_input.iloc[0].to_dict()}")
    print(f"Stroke Risk Probability (Class 1): {stroke_prob[0][1]:.4f}")
except Exception as e:
    print(f"Stroke Prediction Failed: {e}")
