import requests

BASE_URL = "http://127.0.0.1:5000"

print("--- DEBUGGING 405 ERROR ---")

# 1. Test GET Request (Expected: 405)
print("\n1. Testing GET /predict_heart (Expect 405)...")
try:
    response = requests.get(f"{BASE_URL}/predict_heart")
    print(f"Status Code: {response.status_code}")
    print(f"Content: {response.text[:100]}") # Print first 100 chars
except Exception as e:
    print(f"GET failed: {e}")

# 2. Test OPTIONS Request (Preflight)
print("\n2. Testing OPTIONS /predict_heart (Expect 200 via CORS)...")
try:
    response = requests.options(f"{BASE_URL}/predict_heart")
    print(f"Status Code: {response.status_code}")
    print(f"Headers: {response.headers}")
except Exception as e:
    print(f"OPTIONS failed: {e}")

# 3. Test POST Request (Valid)
print("\n3. Testing POST /predict_heart (Valid data)...")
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
    response = requests.post(f"{BASE_URL}/predict_heart", json=heart_data)
    print(f"Status Code: {response.status_code}")
    if response.status_code != 200:
        print(f"Error Content: {response.text}")
except Exception as e:
    print(f"POST failed: {e}")
