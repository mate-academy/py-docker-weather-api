FROM python:3.10-alpine

WORKDIR /app

RUN pip install --no-cache-dir requests

COPY app/ app/

CMD ["python", "app/main.py"]