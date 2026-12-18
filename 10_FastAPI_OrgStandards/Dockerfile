#FROM org-python:3.12-v1
#FROM org-python:3.16-rc-slim-v1
FROM org-python:3.14-slim-v1

# Base image already runs as appuser with an activated venv,
# so dependencies install into /home/appuser/.venv as non-root.
# Python 3.14 is stable, so pip gets prebuilt wheels (no compiler needed).
COPY --chown=appuser:appgroup requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application with appropriate ownership
COPY --chown=appuser:appgroup cors_FastAPI.py .
COPY --chown=appuser:appgroup index.html .

# Run as non-root user (inherited from base, stated explicitly)
USER appuser:appgroup

EXPOSE 8000

CMD ["uvicorn", "cors_FastAPI:app", "--host", "0.0.0.0", "--port", "8000"]
