FROM python:3.12.4-slim

WORKDIR /app

COPY config/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python3", "main.py"]
