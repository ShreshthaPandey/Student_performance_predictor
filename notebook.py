import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("student_model.pkl")

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Performance Predictor")
st.write("Enter the student's details below to predict the exam score.")

st.divider()

# Inputs
study_hours = st.number_input(
    "📚 Study Hours Per Day",
    min_value=0.0,
    max_value=24.0,
    value=5.0,
    step=0.5
)

attendance = st.slider(
    "🏫 Attendance Percentage",
    0, 100, 75
)

mental_health = st.slider(
    "😊 Mental Health Rating",
    1, 10, 5
)

sleep_hours = st.number_input(
    "😴 Sleep Hours",
    min_value=0.0,
    max_value=12.0,
    value=7.0,
    step=0.5
)

part_time_job = st.selectbox(
    "💼 Part Time Job",
    ["No", "Yes"]
)

# Convert Yes/No to 0/1
part_time_job = 1 if part_time_job == "Yes" else 0

if st.button("Predict Score"):

    features = np.array([[
        study_hours,
        attendance,
        mental_health,
        sleep_hours,
        part_time_job
    ]])

    prediction = model.predict(features)

    st.success(f"🎯 Predicted Exam Score: {prediction[0]:.2f}")