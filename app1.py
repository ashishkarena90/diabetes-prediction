import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Load files
model = joblib.load("Log_diabetes.pkl")   # ya Log_diabetes.pkl
columns = joblib.load("colums.pkl")

st.title("🩺 Diabetes Prediction App")
st.write("Enter patient details:")

# Inputs
gender = st.selectbox("Gender (0 = Female, 1 = Male)", [0,1])
age = st.number_input("Age", 1, 100, 25)
hypertension = st.selectbox("Hypertension (0 = No, 1 = Yes)", [0,1])
heart_disease = st.selectbox("Heart Disease (0 = No, 1 = Yes)", [0,1])
bmi = st.number_input("BMI", 10.0, 50.0, 22.0)
hba1c = st.number_input("HbA1c Level", 3.0, 15.0, 5.5)
glucose = st.number_input("Blood Glucose Level", 50, 300, 100)

# Smoking
smoking = st.selectbox("Smoking History", ["former", "never", "unknown"])

# One-hot encoding
data = {
    'gender': gender,
    'age': age,
    'hypertension': hypertension,
    'heart_disease': heart_disease,
    'bmi': bmi,
    'HbA1c_level': hba1c,
    'blood_glucose_level': glucose,
    'smoking_history_former': 1 if smoking == "former" else 0,
    'smoking_history_never': 1 if smoking == "never" else 0,
    'smoking_history_unknown': 1 if smoking == "unknown" else 0
}

# Convert to DataFrame
input_df = pd.DataFrame([data])

# Ensure correct column order
input_df = input_df[columns]

# Predict
if st.button("Predict"):
    prediction = model.predict(input_df)

    if prediction[0] == 1:
        st.error("⚠️ High Risk of Diabetes")
    else:
        st.success("✅ Low Risk of Diabetes")