FROM org-python:3.12-v1

# Install dependencies as root during build
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
 
# Copy application with appropriate ownership
COPY cors_FastAPI.py .
COPY index.html .

# Switch to non-root user
USER appuser

EXPOSE 8000

CMD ["uvicorn", "cors_FastAPI:app", "--host", "0.0.0.0", "--port", "8000"]