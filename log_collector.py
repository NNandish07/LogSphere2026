
from flask import Blueprint, request, jsonify
from database import insert_log

log_api = Blueprint("log_api", __name__)


@log_api.route("/api/logs", methods=["POST"])
def receive_log():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON data"}), 400

    source = data.get("source")
    level = data.get("level")
    message = data.get("message")

    if not all([source, level, message]):
        return jsonify({
            "error": "source, level and message are required"
        }), 400

    allowed_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    level = level.upper()

    if level not in allowed_levels:
        return jsonify({"error": "Invalid log level"}), 400

    insert_log(source, level, message)

    return jsonify({
        "status": "success",
        "message": "Log received successfully"
    }), 201
