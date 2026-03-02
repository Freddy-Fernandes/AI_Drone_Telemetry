import requests
import random
import time
import threading

API_URL = "http://127.0.0.1:8000/predict"

DRONES = [f"DRONE-{i}" for i in range(1, 11)]

def generate_telemetry(drone_id):
    # Mostly normal values
    temperature = random.normalvariate(60, 5)
    battery = random.normalvariate(70, 10)
    altitude = random.normalvariate(100, 15)
    speed = random.normalvariate(40, 5)

    # 10% chance of abnormal spike
    if random.random() < 0.1:
        temperature = random.uniform(90, 110)
        battery = random.uniform(5, 15)
        altitude = random.uniform(5, 20)
        speed = random.uniform(60, 90)

    return {
        "drone_id": drone_id,
        "temperature": temperature,
        "battery": battery,
        "altitude": altitude,
        "speed": speed
    }

def send_data(drone_id):
    while True:
        telemetry = generate_telemetry(drone_id)
        try:
            response = requests.post(API_URL, json=telemetry)
            print(f"{drone_id} → {response.json()}")
        except Exception as e:
            print(f"Error sending data for {drone_id}: {e}")

        time.sleep(5)

if __name__ == "__main__":
    for drone in DRONES:
        thread = threading.Thread(target=send_data, args=(drone,))
        thread.daemon = True
        thread.start()

    while True:
        time.sleep(1)