import time
import re
import json
import os

LOG_FILE = "/var/log/syslog"   # Your log file
ERROR_PATTERN = r"(error|failed)"
THRESHOLD = 5
TIME_WINDOW = 60
ALERT_FILE = "alerts.json"

def save_alert(message):
    """Save alerts into a JSON file"""
    if not os.path.exists(ALERT_FILE):
        with open(ALERT_FILE, "w") as f:
            json.dump([], f)

    with open(ALERT_FILE, "r+") as f:
        alerts = json.load(f)
        alerts.append({
            "alert": message,
            "time": time.ctime()
        })
        f.seek(0)
        json.dump(alerts, f, indent=2)

def monitor_log():
    print("🔍 Monitoring logs for errors...")
    error_count = 0
    start_time = time.time()

    with open(LOG_FILE, "r") as f:
        f.seek(0, 2)  # start at end
        while True:
            line = f.readline()
            if not line:
                time.sleep(1)
                continue

            if re.search(ERROR_PATTERN, line, re.IGNORECASE):
                error_count += 1
                print(f"⚠️ Found issue: {line.strip()}")

            if time.time() - start_time > TIME_WINDOW:
                if error_count >= THRESHOLD:
                    msg = f"🚨 ALERT: {error_count} issues found in last {TIME_WINDOW} seconds"
                    print(msg)
                    save_alert(msg)  # 🔥 Save alert to JSON
                error_count = 0
                start_time = time.time()

if __name__ == "__main__":
    monitor_log()
