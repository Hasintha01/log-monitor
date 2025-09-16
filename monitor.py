import time
import re

LOG_FILE = "/var/log/syslog"   # Ubuntu system log
ERROR_PATTERN = r"(error|failed)"  # regex for matching
THRESHOLD = 5
TIME_WINDOW = 60  # seconds

def monitor_log():
    print("🔍 Monitoring logs for errors...")
    error_count = 0
    start_time = time.time()

    with open(LOG_FILE, "r") as f:
        f.seek(0, 2)  # move to end of file
        while True:
            line = f.readline()
            if not line:
                time.sleep(1)
                continue

            if re.search(ERROR_PATTERN, line, re.IGNORECASE):
                error_count += 1
                print(f"⚠️ Found issue: {line.strip()}")

            # Check time window
            if time.time() - start_time > TIME_WINDOW:
                if error_count >= THRESHOLD:
                    print(f"🚨 ALERT: {error_count} issues found in last {TIME_WINDOW} seconds")
                # reset
                error_count = 0
                start_time = time.time()

if __name__ == "__main__":
    monitor_log()
