import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Simulate normal telemetry data
np.random.seed(42)

normal_data = pd.DataFrame({
    "temperature": np.random.normal(60, 5, 1000),
    "battery": np.random.normal(70, 10, 1000),
    "altitude": np.random.normal(100, 15, 1000),
    "speed": np.random.normal(40, 5, 1000)
})

# Train Isolation Forest
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(normal_data)

# Save model
joblib.dump(model, "drone_anomaly_model.pkl")

print("Model trained and saved successfully.")