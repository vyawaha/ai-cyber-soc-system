import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Create dummy dataset if not exists
def create_dataset():
    data = []

    for _ in range(500):
        packet = np.random.randint(100, 5000)
        failed = np.random.randint(0, 30)
        rate = np.random.randint(50, 1000)

        if rate > 800:
            label = "DoS"
        elif failed > 15:
            label = "Brute Force"
        elif rate > 300:
            label = "Probe"
        else:
            label = "Normal"

        data.append([packet, failed, rate, label])

    df = pd.DataFrame(data, columns=[
        "packet_size", "failed_logins", "request_rate", "attack_type"
    ])

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/dataset.csv", index=False)
    return df


# Load or create dataset
if not os.path.exists("data/dataset.csv"):
    df = create_dataset()
else:
    df = pd.read_csv("data/dataset.csv")

# Features
X = df[["packet_size", "failed_logins", "request_rate"]]
y = df["attack_type"]

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/model.pkl")

print("✅ Model trained and saved successfully!")

