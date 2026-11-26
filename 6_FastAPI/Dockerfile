FROM python:3.12-slim

WORKDIR /app

COPY cors_FastAPI.py .
COPY index.html .
COPY requirements.txt .
EXPOSE 8000
RUN pip install --no-cache-dir -r requirements.txt
CMD ["uvicorn" ,"cors_FastAPI:app", "--host", "0.0.0.0", "--port", "8000"]

