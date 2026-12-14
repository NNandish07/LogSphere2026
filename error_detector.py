
from database import get_all_logs


def detect_errors():
    logs = get_all_logs()

    errors = [
        log for log in logs
        if log["level"] in ("ERROR", "CRITICAL")
    ]

    return errors
