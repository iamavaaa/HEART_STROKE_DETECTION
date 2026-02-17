# StrokeNova — Advanced Health Analytics

A machine learning-powered web application for predicting **Heart Disease** and **Stroke** risk based on clinical health parameters.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-3.1-green)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7-orange)

---

## 📋 Table of Contents

- [About](#about)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Datasets](#datasets)
- [Model Training](#model-training)

---

## About

According to the [World Health Organization](https://www.who.int/) (WHO), cardiovascular diseases are the **#1 cause of death globally**, and stroke is the **2nd leading cause**, responsible for approximately 11% of total deaths.

**StrokeNova** uses trained Random Forest classifiers to assess an individual's risk of heart disease and stroke based on their health and lifestyle factors — providing instant risk scores and personalized recommendations.

---

## Features

- 🔐 **User Authentication** — Secure login/registration with hashed passwords
- ❤️ **Heart Disease Prediction** — 13-parameter clinical risk assessment
- 🧠 **Stroke Prediction** — 10-parameter lifestyle & health risk assessment
- 📊 **Risk Scoring** — Probability-based percentage risk output
- 💡 **Smart Recommendations** — Personalized health advice based on results
- 🎨 **Modern UI** — Responsive, premium landing page and dashboard
- 🔒 **Protected API** — All predictions require authentication

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Browser (Client)                      │
│  Landing Page → Login → Dashboard → Prediction Forms     │
└──────────────────────┬──────────────────────────────────┘
                       │ HTTP Requests
                       ▼
┌─────────────────────────────────────────────────────────┐
│                 Flask Backend (app.py)                    │
│                                                          │
│  Routes:  / → /login → /dashboard → /predict_*           │
│  Auth:    Flask-Login + Werkzeug (scrypt)                 │
│  DB:      SQLite via SQLAlchemy                           │
└──────────┬──────────────────────────┬───────────────────┘
           │                          │
           ▼                          ▼
┌──────────────────┐    ┌──────────────────────┐
│  heart_pipeline   │    │  stroke_pipeline      │
│  Random Forest    │    │  Random Forest        │
│  (13 features)    │    │  (10 features)        │
└──────────────────┘    └──────────────────────┘
```

---

## Tech Stack

| Layer           | Technology                               |
|-----------------|------------------------------------------|
| Frontend        | HTML, CSS, JavaScript                    |
| Backend         | Flask, Flask-CORS                        |
| Authentication  | Flask-Login, Werkzeug (scrypt hashing)   |
| Database        | SQLite via Flask-SQLAlchemy              |
| ML Models       | Scikit-learn Pipelines (Random Forest)   |
| Preprocessing   | ColumnTransformer, OneHotEncoder, StandardScaler, SimpleImputer |

---

## Installation

### Prerequisites

- Python 3.8+
- pip

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/your-username/heartstrokeprediction.git
cd heartstrokeprediction

# 2. Install dependencies
pip install -r requirements.txt

# 3. Train the models (if .pkl files are missing)
python train.py

# 4. Run the application
python app.py
```

The app will be available at **http://127.0.0.1:5000**

---

## Usage

1. **Visit** the landing page at `http://127.0.0.1:5000`
2. **Click** "Start Risk Assessment" to go to the login page
3. **Register** a new account or **login** with existing credentials
4. **Navigate** to the prediction forms from the dashboard
5. **Fill in** your health parameters and click "Analyze"
6. **View** your risk score and personalized recommendations

---

## Project Structure

```
heartstrokeprediction/
│
├── app.py                              # Flask server, routes, auth, API
├── train.py                            # Model training script
├── requirements.txt                    # Python dependencies
├── README.md                           # This file
│
├── heart_pipeline.pkl                  # Trained heart disease model
├── stroke_pipeline.pkl                 # Trained stroke model
├── HeartDiseaseTrain-Test.csv          # Heart disease dataset
├── healthcare-dataset-stroke-data.csv  # Stroke dataset
│
├── templates/
│   ├── landing.html                    # Public landing page
│   ├── login.html                      # Login & registration
│   ├── dashboard.html                  # User dashboard
│   └── index.html                      # Prediction forms
│
├── static/
│   ├── style.css                       # Global stylesheet
│   └── script.js                       # Client-side logic
│
└── instance/
    └── users.db                        # SQLite DB (auto-created)
```

---

## Datasets

| Dataset | Source | Target | Records |
|---------|--------|--------|---------|
| HeartDiseaseTrain-Test.csv | [Kaggle - Heart Disease](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset) | `target` (0/1) | ~1,000 |
| healthcare-dataset-stroke-data.csv | [Kaggle - Stroke Prediction](https://www.kaggle.com/fedesoriano/stroke-prediction-dataset) | `stroke` (0/1) | ~5,110 |

---

## Model Training

Both models use **Scikit-learn Pipelines** with automatic preprocessing:

### Heart Disease Model
- **Features**: Age, Sex, Chest Pain Type, Resting BP, Cholesterol, Fasting Blood Sugar, Resting ECG, Max Heart Rate, Exercise Angina, Oldpeak, Slope, Major Vessels, Thalassemia
- **Preprocessing**: StandardScaler (numerical) + OneHotEncoder (categorical)
- **Classifier**: RandomForestClassifier (100 estimators)

### Stroke Model
- **Features**: Gender, Age, Hypertension, Heart Disease, Ever Married, Work Type, Residence Type, Avg Glucose Level, BMI, Smoking Status
- **Preprocessing**: SimpleImputer (numerical, handles missing BMI) + OneHotEncoder (categorical)
- **Classifier**: RandomForestClassifier (100 estimators, class_weight='balanced')

To retrain the models:
```bash
python train.py
```

---

## License

This project is for educational purposes.

---

> Built with ❤️ using Flask & Scikit-learn
