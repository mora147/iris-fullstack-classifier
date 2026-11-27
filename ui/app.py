import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000")

st.title("Iris Flower Classifier")
st.write("Enter the four flower measurements in centimetres.")

with st.form("iris_form"):
    sepal_length = st.number_input("Sepal length (cm)", min_value=0.0, value=5.1, step=0.1)
    sepal_width = st.number_input("Sepal width (cm)", min_value=0.0, value=3.5, step=0.1)
    petal_length = st.number_input("Petal length (cm)", min_value=0.0, value=1.4, step=0.1)
    petal_width = st.number_input("Petal width (cm)", min_value=0.0, value=0.2, step=0.1)
    submitted = st.form_submit_button("Predict")

if submitted:
    features = [sepal_length, sepal_width, petal_length, petal_width]
    try:
        response = requests.post(
            f"{API_URL}/predict",
            json={"feature_array": features},
            timeout=15,
        )
        response.raise_for_status()
        species = response.json()["prediction"]["class_name"]
        st.success(f"Predicted species: {species.capitalize()}")
    except (requests.RequestException, KeyError, ValueError) as error:
        st.error(f"Prediction failed: {error}")
