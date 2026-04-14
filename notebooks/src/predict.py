import os
import joblib
import numpy as np

# --------- SAFE MODEL PATH ----------
BASE_DIR = os.path.abspath(os.path.join(__file__, "../../.."))
model_path = os.path.join(BASE_DIR, "models", "model.pkl")

# --------- LOAD MODEL ----------
model = joblib.load(model_path)

# --------- PREDICT FUNCTION ----------
import pandas as pd

def predict_attack(packet_size, failed_logins, request_rate):
    features = pd.DataFrame([{
        "packet_size": packet_size,
        "failed_logins": failed_logins,
        "request_rate": request_rate
    }])
    return model.predict(features)[0]

# --------- TEST RUN ----------
if __name__ == "__main__":
    print("Testing model prediction...")

    result = predict_attack(1200, 2, 300)

    print("Prediction:", result)