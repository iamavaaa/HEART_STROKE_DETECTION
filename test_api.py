import requests
import json
import time

print("Waiting for server to start...")
time.sleep(5) # Give app.py time to launch

BASE_URL = "http://127.0.0.1:5000"

# Test Heart
heart_data = {
    'age': 60,
    'sex': 'Male',
    'chest_pain_type': 'Typical angina',
    'resting_blood_pressure': 145,
    'cholestoral': 233,
    'fasting_blood_sugar': 'Greater than 120 mg/ml',
    'rest_ecg': 'Normal',
    'Max_heart_rate': 150,
    'exercise_induced_angina': 'No',
    'oldpeak': 2.3,
    'slope': 'Downsloping',
    'vessels_colored_by_flourosopy': 'Zero',
    'thalassemia': 'Fixed Defect'
}

try:
    print("\nTesting /predict_heart...")
    response = requests.post(f"{BASE_URL}/predict_heart", json=heart_data)
    if response.status_code == 200:
        print("Success:", response.json())
    else:
        print("Failed:", response.text)
except Exception as e:
    print("Error connecting to /predict_heart:", e)


# Test Stroke
stroke_data = {
    'gender': 'Female',
    'age': 79,
    'hypertension': 1,
    'heart_disease': 0,
    'ever_married': 'Yes',
    'work_type': 'Self-employed',
    'Residence_type': 'Rural',
    'avg_glucose_level': 174.12,
    'bmi': 24.0,
    'smoking_status': 'never smoked'
}

try:
    print("\nTesting /predict_stroke...")
    response = requests.post(f"{BASE_URL}/predict_stroke", json=stroke_data)
    if response.status_code == 200:
        print("Success:", response.json())
    else:
        print("Failed:", response.text)
except Exception as e:
    print("Error connecting to /predict_stroke:", e)
