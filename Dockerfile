# Use an official lightweight Python image
FROM python:3.12-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1

# Set working directory
WORKDIR /app

# Copy package configuration and source code
COPY pyproject.toml README.md ./
COPY src/ ./src/

# Install application dependencies
RUN python -m pip install --upgrade pip \
    && python -m pip install .

# Copy application files
COPY main.py ./
COPY alembic.ini ./
COPY migrations/ ./migrations/
COPY artifacts/ ./artifacts/

# Create a non-root application user
RUN useradd --create-home appuser \
    && chown -R appuser:appuser /app

USER appuser

# Expose application port
EXPOSE 8500

# Start FastAPI application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8500"]