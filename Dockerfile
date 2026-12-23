FROM python:3.14-alpine

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install --no-cache-dir requests==2.34.2

COPY app/main.py .

USER nobody

CMD ["python", "main.py"]
