FROM python:3.12.4-slim

WORKDIR /app

COPY config/requirements.txt ./requirements.txt
COPY config/category_config.yaml ./config.yaml
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Optional but recommended
ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python3", "main.py"]
