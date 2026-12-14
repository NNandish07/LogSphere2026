
import logging
import requests
import time
import random

SERVER_URL = "http://127.0.0.1:5000/api/logs"


class CentralLogHandler(logging.Handler):
    def emit(self, record):
        data = {
            "source": "Payment-Processing",
            "level": record.levelname,
            "message": self.format(record)
        }

        try:
            response = requests.post(SERVER_URL, json=data, timeout=5)
            print(f"Sent {record.levelname}: {response.status_code}")
        except requests.RequestException as error:
            print("Log transmission failed:", error)


logger = logging.getLogger("PaymentApplication")
logger.setLevel(logging.DEBUG)
logger.addHandler(CentralLogHandler())

events = [
    (logging.INFO, "Payment processed successfully"),
    (logging.INFO, "Transaction initiated"),
    (logging.WARNING, "Payment processing delay"),
    (logging.ERROR, "Payment gateway connection failed"),
    (logging.CRITICAL, "Payment service unavailable")
]

print("Payment Processing Application started")

while True:
    level, message = random.choice(events)
    logger.log(level, message)
    time.sleep(3)
