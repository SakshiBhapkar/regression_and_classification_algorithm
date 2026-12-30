import streamlit as st
import joblib

# Load trained model
import streamlit as st
import joblib
import zipfile
import os

# Get current directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ZIP file location
zip_path = os.path.join(BASE_DIR, "loginwatch_iam_model.zip")

# Extraction folder
extract_path = os.path.join(BASE_DIR, "extracted_model")

# Extract ZIP
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_path)

# Load model
model_path = os.path.join(extract_path, "model.pkl")

model = joblib.load(model_path)

st.title("Login Activity Prediction")

st.success("Model loaded successfully!")

# Website title
st.title("Machine Learning Prediction System")

st.write("Enter the required details below.")

# Example input
# Replace these with your actual model features
# feature1 = st.number_input("Feature 1")
# feature2 = st.number_input("Feature 2")

# Prediction button
if st.button("Predict"):

    # Replace with your actual input format
    # prediction = model.predict([[feature1, feature2]])

    st.success("Prediction will appear here!")
