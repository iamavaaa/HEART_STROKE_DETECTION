import requests
import time

BASE_URL = "http://127.0.0.1:5000"
session = requests.Session()

print("--- TESTING AUTH FLOW ---")

# 1. Access Dashboard without login (Expect Redirect/401)
print("\n1. Accessing /dashboard without login...")
resp = session.get(f"{BASE_URL}/dashboard", allow_redirects=False)
print(f"Status: {resp.status_code} (Expected 302 Redirect or 401)")
if resp.status_code == 302:
    print(f"Redirected to: {resp.headers.get('Location')}")

# 2. Register New User
username = f"testuser_{int(time.time())}"
password = "password123"
print(f"\n2. Registering user '{username}'...")
register_data = {'username': username, 'password': password}
resp = session.post(f"{BASE_URL}/register", data=register_data, allow_redirects=False)
print(f"Status: {resp.status_code} (Expected 302 Redirect to /dashboard or /login)")
if resp.status_code == 302:
     print(f"Redirected to: {resp.headers.get('Location')}")

# 3. Access Dashboard WITH login (Expect 200)
print("\n3. Accessing /dashboard with session...")
resp = session.get(f"{BASE_URL}/dashboard", allow_redirects=False)
print(f"Status: {resp.status_code} (Expected 200)")
if resp.status_code == 200:
    print("Success: Access Granted")
else:
    print("Failed: Access Denied")

# 4. Test API Endpoint (Protected)
print("\n4. Testing /predict_heart (Protected)...")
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
resp = session.post(f"{BASE_URL}/predict_heart", json=heart_data)
print(f"Status: {resp.status_code} (Expected 200)")

# 5. Logout
print("\n5. Logging out...")
resp = session.get(f"{BASE_URL}/logout", allow_redirects=False)
print(f"Status: {resp.status_code} (Expected 302 Redirect to /landing)")

# 6. Access Dashboard after logout (Expect Redirect)
print("\n6. Accessing /dashboard after logout...")
resp = session.get(f"{BASE_URL}/dashboard", allow_redirects=False)
print(f"Status: {resp.status_code} (Expected 302)")
