# Use a slim Python image for a smaller container
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the core application requirements and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the Flask application files
# The 'server' directory contains your 'app.py' and its 'requirements.txt'
COPY server/ /app/server/

# Copy the static assets and templates
COPY static/ /app/static/
COPY templates/ /app/templates/

# Copy the main UI file and the Gunicorn configuration file
COPY ui.py .

# Expose the port Gunicorn will listen on
EXPOSE 8080

# Run the Flask app with Gunicorn
# 'ui:app' tells Gunicorn to find the 'app' object in 'ui.py'
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "ui:app"]