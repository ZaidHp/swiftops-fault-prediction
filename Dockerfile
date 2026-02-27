# Use a slim Python image to keep the container size down
FROM python:3.12-slim

# Prevent Python from writing pyc files to disk and buffering stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy only the requirements first to leverage Docker cache
COPY requirements.txt .

# Install dependencies (no-cache-dir keeps the image smaller)
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY ./api ./api
COPY ./config ./config
COPY ./schemas ./schemas
COPY ./services ./services
COPY ./ml_models ./ml_models
COPY main.py .

# Expose the port Uvicorn will run on
EXPOSE 8000

# Start the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]