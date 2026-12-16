FROM python:3.11-alpine

LABEL maintainer="Siarhei Nestsiaronak nesterka375@gmail.com"

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements-dev.txt .

RUN pip install --no-cache-dir -r requirements-dev.txt

COPY app ./app

CMD ["python", "app/main.py"]