FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir flask requests openai

EXPOSE 8000

CMD ["python", "server/app.py"]