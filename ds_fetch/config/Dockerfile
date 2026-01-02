FROM public.ecr.aws/lambda/python:3.12

WORKDIR /var/task

COPY lambda_handler.py scraper.py config/ ./

COPY config/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

CMD ["lambda_handler.lambda_handler"]
