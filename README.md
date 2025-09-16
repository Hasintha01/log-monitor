# Log Monitor & DevOps Dashboard

A Python + Flask project that monitors system logs, generates alerts, and displays them in a minimalist ISO-themed dashboard. Dockerized for easy deployment.

## Features

- Monitors `/var/log/syslog` for errors.
- Generates alerts and saves them to `alerts.json`.
- REST API with `/alerts` and `/health` endpoints.
- Minimalist ISO-themed frontend dashboard.
- Dockerized for easy deployment.

## Usage

1. Activate virtual environment:
```bash
source venv/bin/activate
