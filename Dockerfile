# Create base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependancies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy rest of the application code
COPY . .

# expose the application port
EXPOSE 8000

# Command to run FASTAPI application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]

