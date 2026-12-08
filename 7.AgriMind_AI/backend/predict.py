import joblib
import pandas as pd

# Load the trained crop recommendation model
model = joblib.load("models/crop_recommendation_model.pkl")


def predict_crop(N, P, K, temperature, humidity, ph, rainfall):

    input_data = pd.DataFrame([{
        "N": N,
        "P": P,
        "K": K,
        "temperature": temperature,
        "humidity": humidity,
        "ph": ph,
        "rainfall": rainfall
    }])

    prediction = model.predict(input_data)

    return prediction[0]