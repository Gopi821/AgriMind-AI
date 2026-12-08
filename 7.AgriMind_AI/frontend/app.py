
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="AgriMind AI",
    page_icon="🌱",
    layout="wide"
)

# Main title
st.title("🌱 AgriMind AI")
st.subheader("AI-Powered Smart Agriculture Decision Copilot")

st.write(
    "Enter your soil nutrients and weather conditions "
    "to get an AI-based crop recommendation."
)

# Section heading
st.header("🌾 Crop Recommendation")

# Input fields
col1, col2 = st.columns(2)

with col1:
    N = st.number_input("Nitrogen (N)", min_value=0.0, value=90.0)
    P = st.number_input("Phosphorus (P)", min_value=0.0, value=42.0)
    K = st.number_input("Potassium (K)", min_value=0.0, value=43.0)
    ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)

with col2:
    temperature = st.number_input("Temperature (°C)", value=25.5)
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=80.0)
    rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=200.0)

# Prediction button
if st.button("🌱 Recommend Crop"):

    input_data = {
        "N": N,
        "P": P,
        "K": K,
        "temperature": temperature,
        "humidity": humidity,
        "ph": ph,
        "rainfall": rainfall
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/api/predict-crop",
            json=input_data
        )

        if response.status_code == 200:
            result = response.json()

            st.success(
                f"Recommended Crop: {result['recommended_crop'].upper()}"
            )

            st.write(result["message"])

        else:
            st.error("Crop prediction failed. Please try again.")

    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to AgriMind AI backend. Please start FastAPI.")

