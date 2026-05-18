# Base image containing Python runtime
# We use slim version because it is smaller and lightweight
FROM python:3.11-slim

WORKDIR /app

# We copy requirements separately for Docker layer caching
# so dependencies are not reinstalled every build
COPY requirements.txt .

# Install Python dependencies inside image
# RUN commands execute during image build time
RUN pip install -r requirements.txt

# Copy all files from current host directory into container
#
# First dot  (source):
# current host directory
#
# Second dot (destination):
# current WORKDIR inside container (/app)
#
# This copies:
# - app.py
# - other project files
COPY . .

# Document that application uses port 5000
#
# EXPOSE does NOT actually publish/open port
# It only acts as metadata/documentation
EXPOSE 5000

# Default command executed when container starts
#
# CMD executes during container runtime
# If this process stops, container stops
CMD ["python", "app.py"]
