FROM python:3.14-alpine

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install --no-cache-dir requests python-dotenv

COPY app/main.py .

CMD ["python", "main.py"]