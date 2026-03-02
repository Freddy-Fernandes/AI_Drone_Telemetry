from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import datetime
import csv
import os

app = FastAPI()

model = joblib.load("drone_anomaly_model.pkl")

class Telemetry(BaseModel):
    drone_id: str
    temperature: float
    battery: float
    altitude: float
    speed: float

def classify_severity(anomaly: bool, score: float):
    if anomaly:
        if score < -0.2:
            return "CRITICAL"
        else:
            return "WARNING"
    return "NORMAL"

@app.post("/predict")
def predict_anomaly(data: Telemetry):

    input_data = np.array([[ 
        data.temperature,
        data.battery,
        data.altitude,
        data.speed
    ]])

    prediction = model.predict(input_data)
    score = model.decision_function(input_data)

    is_anomaly = bool(prediction[0] == -1)
    severity = classify_severity(is_anomaly, score[0])

    timestamp = datetime.datetime.now().isoformat()

    result = {
        "drone_id": data.drone_id,
        "timestamp": timestamp,
        "anomaly": is_anomaly,
        "severity": severity,
        "anomaly_score": float(score[0])
    }

    log_to_csv(result)

    return result


def log_to_csv(data):
    file_exists = os.path.isfile("prediction_logs.csv")

    with open("prediction_logs.csv", mode="a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(data)