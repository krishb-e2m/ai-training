FROM python:3.12-slim

# Keep Python output unbuffered so container logs show up immediately
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

EXPOSE 8000

# Use exec so gunicorn becomes PID 1 and handles stop signals cleanly
CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:${PORT:-8000} main:app"]
