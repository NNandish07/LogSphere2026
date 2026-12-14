
from flask import Flask, render_template, jsonify, Response
import csv
import io

from database import (
    initialize_database,
    get_all_logs,
    get_log_statistics
)

from log_collector import log_api
from error_detector import detect_errors


# Initialize Flask application
app = Flask(__name__)

# Register centralized log collection API
app.register_blueprint(log_api)

# Initialize database for local and hosted execution
initialize_database()


# Main dashboard
@app.route("/")
def dashboard():
    return render_template("dashboard.html")


# Fetch all logs
@app.route("/api/logs", methods=["GET"])
def fetch_logs():
    return jsonify(get_all_logs())


# Fetch log statistics
@app.route("/api/statistics", methods=["GET"])
def statistics():
    return jsonify(get_log_statistics())


# Fetch detected errors
@app.route("/api/errors", methods=["GET"])
def fetch_errors():
    return jsonify(detect_errors())


# Export all logs as CSV
@app.route("/api/export", methods=["GET"])
def export_logs():
    logs = get_all_logs()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "Timestamp",
        "Source",
        "Level",
        "Message",
        "Error Detected"
    ])

    for log in logs:
        writer.writerow([
            log["id"],
            log["timestamp"],
            log["source"],
            log["level"],
            log["message"],
            log["error_detected"]
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=logsphere_report.csv"
        }
    )


# Start application locally
if __name__ == "__main__":
    print("LogSphere Monitoring System Started")
    print("Dashboard: http://127.0.0.1:5000")

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )
