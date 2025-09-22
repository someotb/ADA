FROM python:3.11-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir

CMD ["python3", "-m", "http.server", "8080"]
