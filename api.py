from flask import Flask, jsonify, send_from_directory
import json, os

app = Flask(__name__, static_folder="frontend")
ALERT_FILE = "alerts.json"

@app.route("/alerts")
def get_alerts():
    """Return latest alerts from alerts.json"""
    try:
        with open(ALERT_FILE, "r") as f:
            data = json.load(f)
    except Exception:
        data = []
    return jsonify(data)

@app.route("/health")
def health():
    return jsonify({"status": "running"})

@app.route("/")
def dashboard():
    return send_from_directory("frontend", "index.html")

if __name__ == "__main__":
    # Running on port 5002 as requested
    app.run(host="0.0.0.0", port=5002)
