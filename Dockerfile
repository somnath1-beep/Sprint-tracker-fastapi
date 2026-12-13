FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --default-timeout=1000 --retries=10 -r requirements.txt
COPY . .

# Run migrations automatically, then start Uvicorn (fixed path: app.main:app)
CMD ["sh", "-c","alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
