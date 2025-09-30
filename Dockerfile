FROM python:3.11-slim

# Prevents Python from writing .pyc and enables unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /code

# Copy and install backend requirements (context is ./backend)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app code (context is ./backend)
COPY app ./app

# Expose FastAPI port (informational)
EXPOSE 8000

# Start the API
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
