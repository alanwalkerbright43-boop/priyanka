# Student Performance Predictor

A Streamlit web app that predicts student performance based on input features using a trained machine learning model.

## Requirements

- Python 3.7+
- Required packages listed in `requirements.txt`

## Installation

1. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Ensure `student_model.pkl` and `features.pkl` are in the same directory as `app.py`.
2. Run the app:
   ```
   streamlit run app.py
   ```
3. Open the provided URL in your browser.
4. Enter the student details and click "Predict" to see the predicted performance.

## Features

- Input fields for Hours Studied, Previous Scores, Extracurricular Activities, Sleep Hours, and Sample Question Papers Practiced.
- Dropdown for Extracurricular Activities (Yes/No).
- Predict button to generate the prediction.
- Clean and simple UI.

## Troubleshooting

- If you encounter errors loading the model or features, ensure `student_model.pkl` and `features.pkl` exist and are valid pickle files.
- For prediction errors, check that the model is compatible with the input format.