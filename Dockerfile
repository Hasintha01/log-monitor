# Use official Python 3.11 slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY . .

# Install dependencies
RUN pip install --no-cache-dir flask

# Expose the Flask port
EXPOSE 5000

# Start both monitor.py and api.py
CMD ["sh", "-c", "python monitor.py & python api.py"]
