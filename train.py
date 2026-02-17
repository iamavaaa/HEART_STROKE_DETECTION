import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer

print("Starting training process...")

# ==========================================
# MODEL 1: HEART DISEASE
# ==========================================
print("Training Heart Disease Model...")
heart_data = pd.read_csv('HeartDiseaseTrain-Test.csv')

# Define columns
categorical_cols_heart = ['sex', 'chest_pain_type', 'fasting_blood_sugar', 'rest_ecg', 'exercise_induced_angina', 'slope', 'vessels_colored_by_flourosopy', 'thalassemia']
numerical_cols_heart = ['age', 'resting_blood_pressure', 'cholestoral', 'Max_heart_rate', 'oldpeak']

# Create Preprocessor
heart_preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_cols_heart),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols_heart)
    ])

# Define Model Pipeline
heart_pipeline = Pipeline(steps=[
    ('preprocessor', heart_preprocessor),
    ('classifier', RandomForestClassifier(random_state=42, n_estimators=100))
])

# Split Data
X_heart = heart_data.drop('target', axis=1)
y_heart = heart_data['target']
X_train_h, X_test_h, y_train_h, y_test_h = train_test_split(X_heart, y_heart, test_size=0.2, random_state=42)

# Train
heart_pipeline.fit(X_train_h, y_train_h)
print(f"Heart Model Accuracy: {heart_pipeline.score(X_test_h, y_test_h):.4f}")

# Save Pipeline
with open('heart_pipeline.pkl', 'wb') as f:
    pickle.dump(heart_pipeline, f)
print("Saved heart_pipeline.pkl")


# ==========================================
# MODEL 2: STROKE
# ==========================================
print("\nTraining Stroke Model...")
stroke_data = pd.read_csv('healthcare-dataset-stroke-data.csv')

# Pre-cleaning (Clean "N/A" strings before Pipeline because types depend on it)
stroke_data = stroke_data.drop('id', axis=1)
stroke_data['bmi'] = pd.to_numeric(stroke_data['bmi'], errors='coerce') 
# Note: NaN values in 'bmi' will be handled by the SimpleImputer in the pipeline

# Define columns
categorical_cols_stroke = ['gender', 'ever_married', 'work_type', 'Residence_type', 'smoking_status']
numerical_cols_stroke = ['age', 'hypertension', 'heart_disease', 'avg_glucose_level', 'bmi']

# Create Preprocessor
stroke_preprocessor = ColumnTransformer(
    transformers=[
        ('num', SimpleImputer(strategy='mean'), numerical_cols_stroke), # Imputes 'bmi' NaN with mean
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols_stroke)
    ])

# Define Model Pipeline
stroke_pipeline = Pipeline(steps=[
    ('preprocessor', stroke_preprocessor),
    ('classifier', RandomForestClassifier(random_state=42, n_estimators=100, class_weight='balanced')) # Added class_weight for stroke imbalance
])

# Split Data
X_stroke = stroke_data.drop('stroke', axis=1)
y_stroke = stroke_data['stroke']
X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(X_stroke, y_stroke, test_size=0.2, random_state=42)

# Train
stroke_pipeline.fit(X_train_s, y_train_s)
print(f"Stroke Model Accuracy: {stroke_pipeline.score(X_test_s, y_test_s):.4f}")

# Save Pipeline
with open('stroke_pipeline.pkl', 'wb') as f:
    pickle.dump(stroke_pipeline, f)
print("Saved stroke_pipeline.pkl")

print("\nProcess Completed Successfully.")