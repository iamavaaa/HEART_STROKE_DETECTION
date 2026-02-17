from flask import Flask, request, jsonify, render_template, redirect, url_for, flash
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import pandas as pd
import pickle
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-prod' # Needed for session and flash messages
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize DB and Login Manager
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User Model
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Load Models
print("Loading models...")
with open('heart_pipeline.pkl', 'rb') as f:
    heart_pipeline = pickle.load(f)

with open('stroke_pipeline.pkl', 'rb') as f:
    stroke_pipeline = pickle.load(f)
print("Models loaded successfully.")

# Routes
@app.route('/')
def landing():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('landing.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password.')
            
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    password = request.form.get('password')
    
    user = User.query.filter_by(username=username).first()
    if user:
        flash('Username already exists.')
        return redirect(url_for('login'))
        
    new_user = User(username=username, password=generate_password_hash(password, method='scrypt'))
    db.session.add(new_user)
    db.session.commit()
    
    login_user(new_user)
    return redirect(url_for('dashboard'))

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('landing'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', name=current_user.username)

# API Endpoints (Protected)
@app.route('/predict_heart', methods=['POST', 'GET'])
@login_required
def predict_heart():
    if request.method == 'GET':
        return jsonify({'message': 'Endpoint is working. Use POST to send data.'}), 200
        
    try:
        data = request.json
        
        # Map frontend keys to backend feature names
        # Pipeline expects text values for categorical columns (OneHotEncoder handles encoding)
        input_data = {
            'age': float(data.get('age', 0)),
            'sex': data.get('sex', 'Male'),
            'chest_pain_type': data.get('chest_pain_type', 'Typical angina'),
            'resting_blood_pressure': float(data.get('resting_blood_pressure', 0)),
            'cholestoral': float(data.get('cholestoral', 0)),
            'fasting_blood_sugar': data.get('fasting_blood_sugar', 'Lower than 120 mg/ml'),
            'rest_ecg': data.get('rest_ecg', 'Normal'),
            'Max_heart_rate': float(data.get('Max_heart_rate', 0)),
            'exercise_induced_angina': data.get('exercise_induced_angina', 'No'),
            'oldpeak': float(data.get('oldpeak', 0)),
            'slope': data.get('slope', 'Upsloping'),
            'vessels_colored_by_flourosopy': data.get('vessels_colored_by_flourosopy', 'Zero'),
            'thalassemia': data.get('thalassemia', 'Normal')
        }
        
        input_df = pd.DataFrame([input_data])
        
        # Predict Probability
        prob = heart_pipeline.predict_proba(input_df)[0][1]
        risk_percentage = round(prob * 100, 2)

        # Recommendations
        recommendations = []
        if risk_percentage > 50:
            recommendations.append("High risk detected. Consult a cardiologist.")
        if input_data['cholestoral'] > 240:
             recommendations.append("High cholesterol. Consider a low-fat diet.")
        if input_data['resting_blood_pressure'] > 130:
             recommendations.append("Monitor blood pressure regularly.")
        if input_data['exercise_induced_angina'] == 'Yes':
             recommendations.append("Exercise induced angina detected. Moderate activity.")
        if not recommendations and risk_percentage < 20:
             recommendations.append("Healthy heart profile! Keep it up.")

        return jsonify({'risk_score': risk_percentage, 'recommendations': recommendations})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 400

@app.route('/predict_stroke', methods=['POST', 'GET'])
@login_required
def predict_stroke():
    if request.method == 'GET':
        return jsonify({'message': 'Endpoint is working. Use POST to send data.'}), 200

    try:
        data = request.json
        
        # Map frontend keys to match pipeline expectations
        # Dashboard form sends text values directly matching the pipeline's expected format
        input_data = {
            'gender': data.get('gender', 'Male'),
            'age': float(data.get('age', 0)),
            'hypertension': int(data.get('hypertension', 0)),
            'heart_disease': int(data.get('heart_disease', 0)),
            'ever_married': data.get('ever_married', 'Yes'),
            'work_type': data.get('work_type', 'Private'),
            'Residence_type': data.get('Residence_type', 'Urban'),
            'avg_glucose_level': float(data.get('avg_glucose_level', 0)),
            'bmi': float(data.get('bmi', 0)),
            'smoking_status': data.get('smoking_status', 'never smoked')
        }
        
        input_df = pd.DataFrame([input_data])
        
        # Predict Probability
        prob = stroke_pipeline.predict_proba(input_df)[0][1]
        risk_percentage = round(prob * 100, 2)

        # Recommendations
        recommendations = []
        if risk_percentage > 50:
            recommendations.append("High stroke risk. Immediate medical checkup advised.")
        if input_data['bmi'] > 30:
             recommendations.append("Obesity indicated. Weight management recommended.")
        if input_data['hypertension'] == 1:
             recommendations.append("Hypertension increases stroke risk. Monitor BP.")
        if input_data['smoking_status'] in ['smokes', 'formerly smoked']:
             recommendations.append("Smoking is a major risk factor. Stop smoking.")
        if input_data['avg_glucose_level'] > 200:
             recommendations.append("High glucose levels. Monitor for diabetes.")
        
        if not recommendations and risk_percentage < 20:
             recommendations.append("Low stroke risk. Maintain healthy habits!")

        return jsonify({'risk_score': risk_percentage, 'recommendations': recommendations})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
