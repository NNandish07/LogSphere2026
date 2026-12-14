
import requests
import random
import time

SERVER_URL = "http://127.0.0.1:5000/api/logs"

applications = ["Application-1", "Application-2", "Payment-Service"]

log_types = [
    ("INFO", "Application running successfully"),
    ("INFO", "User logged in successfully"),
    ("WARNING", "High memory usage detected"),
    ("ERROR", "Database connection failed"),
    ("CRITICAL", "Application service unavailable"),
    ("DEBUG", "Processing incoming request")
]

print("Starting sample log generation...")

while True:
    source = random.choice(applications)
    level, message = random.choice(log_types)

    log_data = {
        "source": source,
        "level": level,
        "message": message
    }

    try:
        response = requests.post(SERVER_URL, json=log_data, timeout=5)
        print(f"{source} | {level} | {response.status_code} | {message}")
    except requests.RequestException as error:
        print("Could not send log:", error)

    time.sleep(2)
