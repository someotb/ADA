FROM python:3.10-slim

RUN pip install flask

COPY server.py .

EXPOSE 8000

CMD ["python", "server.py"]