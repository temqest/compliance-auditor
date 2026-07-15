# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory in the container
WORKDIR /app

# Install system dependencies
# These are required by `unstructured` for parsing PDFs, Word docs, etc.
RUN apt-get update && apt-get install -y \
    build-essential \
    libmagic-dev \
    poppler-utils \
    tesseract-ocr \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy the pyproject.toml first to leverage Docker layer caching
COPY pyproject.toml .

# Copy the rest of the application code so setuptools can find the packages
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir .

# Expose the port the app runs on
EXPOSE 8000

# The default command runs the FastAPI server
# This will be overridden by docker-compose for the Celery worker
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
