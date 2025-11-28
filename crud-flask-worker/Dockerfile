FROM python:3.12-slim
WORKDIR /app
COPY ../backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY ../backend /app
COPY celery_worker.py /app/celery_worker.py
CMD ["celery", "-A", "celery_worker.celery", "worker", "--loglevel=info"]