#FROM python:3.16-rc-slim-trixie
FROM python:3.14-slim-trixie
LABEL author="Balwant"
LABEL project="Learning Demo"
# Create organization standard group and user
RUN groupadd --gid 10001 appgroup && \
    useradd --uid 10001 \
            --gid appgroup \
            --create-home \
            --shell /bin/bash \
            appuser

# Configure environment variables
ENV HOME=/home/appuser \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# Set default working directory
WORKDIR /home/appuser

# Ensure home directory ownership
RUN chown -R appuser:appgroup /home/appuser

# Switch to non-root user
USER appuser:appgroup

# Create Python virtual environment
RUN python -m venv /home/appuser/.venv

ENV VIRTUAL_ENV=/home/appuser/.venv
ENV PATH="${VIRTUAL_ENV}/bin:${PATH}"

# Verify configuration
# RUN echo "Current working directory:" && pwd && \
#     echo "List of files:" && ls -l && \
#     echo "Current user:" && whoami && \
#     echo "User permissions:" && id

