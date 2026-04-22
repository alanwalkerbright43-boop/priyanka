import streamlit as st
import pickle
import numpy as np

# Load the trained model and feature names
try:
    with open('student_model.pkl', 'rb') as model_file:
        model = pickle.load(model_file)
    with open('features.pkl', 'rb') as features_file:
        features = pickle.load(features_file)
except FileNotFoundError as e:
    st.error(f"Error loading model or features: {e}")
    st.stop()
except Exception as e:
    st.error(f"Unexpected error loading files: {e}")
    st.stop()

# Set the title of the app
st.title("Student Performance Predictor")

# Create input fields for user data
st.header("Enter Student Details")

# Number input for Hours Studied
hours_studied = st.number_input("Hours Studied", min_value=0.0, step=0.1, value=0.0)

# Number input for Previous Scores
previous_scores = st.number_input("Previous Scores", min_value=0.0, max_value=100.0, step=0.1, value=0.0)

# Dropdown for Extracurricular Activities
extracurricular = st.selectbox("Extracurricular Activities", options=["No", "Yes"])

# Number input for Sleep Hours
sleep_hours = st.number_input("Sleep Hours", min_value=0.0, step=0.1, value=0.0)

# Number input for Sample Question Papers Practiced
sample_papers = st.number_input("Sample Question Papers Practiced", min_value=0, step=1, value=0)

# Predict button
if st.button("Predict"):
    try:
        # Convert Extracurricular Activities to numerical value
        extra_num = 1 if extracurricular == "Yes" else 0
        
        # Arrange inputs in the same order as features.pkl
        input_data = [
            hours_studied,
            previous_scores,
            extra_num,
            sleep_hours,
            sample_papers
        ]
        
        # Convert inputs into a 2D array for prediction
        input_array = np.array([input_data])
        
        # Make prediction using the model
        prediction = model.predict(input_array)
        
        # Display the result clearly
        st.success(f"Predicted Performance: {prediction[0]}")
        
    except Exception as e:
        st.error(f"Error during prediction: {e}")