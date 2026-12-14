
import logging
import requests
import time
import random

SERVER_URL = "http://127.0.0.1:5000/api/logs"


class CentralLogHandler(logging.Handler):
    def emit(self, record):
        data = {
            "source": "Employee-Management",
            "level": record.levelname,
            "message": self.format(record)
        }

        try:
            response = requests.post(SERVER_URL, json=data, timeout=5)
            print(f"Sent {record.levelname}: {response.status_code}")
        except requests.RequestException as error:
            print("Log transmission failed:", error)


logger = logging.getLogger("EmployeeApplication")
logger.setLevel(logging.DEBUG)
logger.addHandler(CentralLogHandler())

events = [
    (logging.INFO, "Employee logged in successfully"),
    (logging.INFO, "Employee profile updated"),
    (logging.WARNING, "Slow database response"),
    (logging.ERROR, "Employee database query failed"),
    (logging.CRITICAL, "Employee service unavailable")
]

print("Employee Management Application started")

while True:
    level, message = random.choice(events)
    logger.log(level, message)
    time.sleep(3)
