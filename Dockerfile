FROM python:3.12-alpine

LABEL maintainer="wojthecode@github"

ENV PYTHONUNBUFFERED=1

WORKDIR /docker-weather-api

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "app/main.py"]