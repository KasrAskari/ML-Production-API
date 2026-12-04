# ML Production API

A production-oriented machine learning prediction service built with **FastAPI, PostgreSQL, Redis, Docker, and SQLAlchemy**.

This project demonstrates how to package and deploy a machine learning model behind a REST API, integrate persistent storage and caching, manage database migrations, and handle service failures.

## Overview

ML Production API provides a RESTful interface for serving machine learning predictions.

The application combines a trained Scikit-learn model with a FastAPI backend, PostgreSQL for prediction history, and Redis for caching repeated requests.

The entire stack can be launched using Docker Compose.

## Key Features

- REST API built with FastAPI
- Machine learning inference using Scikit-learn
- PostgreSQL integration for prediction history
- Redis-based prediction caching with configurable TTL
- SQLAlchemy database integration
- Alembic database migrations
- Docker and Docker Compose deployment
- Health checks for application and infrastructure services
- Structured application logging and error handling
- Non-root API container execution
- Input validation and automated tests
- Graceful prediction handling when Redis is unavailable

## Architecture

```text
                 Client
                   |
                   v
             FastAPI Service
                   |
          +--------+--------+
          |                 |
          v                 v
     ML Model           Redis Cache
          |                 |
          |            Cache Hit?
          |                 |
          |          +------+------+
          |          |             |
          |         Yes            No
          |          |             |
          |          |             v
          |          |       Model Inference
          |          |             |
          |          |             v
          |          |        PostgreSQL
          |          |             |
          +----------+-------------+
                     |
                     v
               API Response
```

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| API Framework | FastAPI |
| ML Framework | Scikit-learn |
| Model Serialization | Joblib |
| Database | PostgreSQL 17 |
| Cache | Redis 7 |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Testing | Pytest, HTTPX |
| ASGI Server | Uvicorn |

## Project Structure

```text
ml-production-api/
│
├── artifacts/
│   └── model.joblib
│
├── migrations/
│   ├── versions/
│   └── env.py
│
├── src/
│   └── database_caching/
│       ├── api/
│       ├── services/
│       ├── config.py
│       ├── cache.py
│       ├── database.py
│       ├── model_loader.py
│       └── models.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── main.py
├── pyproject.toml
├── README.md
└── LICENSE
```

## Getting Started

### Prerequisites

Make sure the following tools are installed:

- Python 3.12+
- Docker Desktop
- Docker Compose
- Git

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd ml-production-api
```

### 2. Configure Environment Variables

Create your local environment file from the example:

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

Update `.env` with your own configuration.

Example:

```dotenv
POSTGRES_USER=ai_user
POSTGRES_PASSWORD=your_strong_password
POSTGRES_DB=prediction_db

CACHE_TTL=300
```

Never commit your actual `.env` file or expose production credentials.

### 3. Start the Application

Build and start all services:

```bash
docker compose up -d --build
```

Docker Compose starts:

- FastAPI application
- PostgreSQL database
- Redis cache

Database migrations are applied automatically before the API starts.

### 4. Verify the Services

```bash
docker compose ps
```

Check the API health endpoint:

```text
http://localhost:8501/health
```

Interactive API documentation:

```text
http://localhost:8501/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application and dependency health |
| POST | `/predict` | Generate a machine learning prediction |
| GET | `/predictions` | Retrieve prediction history |

### Prediction Example

The prediction endpoint expects exactly 30 numerical input features.

**Request:**

```json
{
  "features": [
    17.99, 10.38, 122.8, 1001.0, 0.1184,
    0.2776, 0.3001, 0.1471, 0.2419, 0.07871,
    1.095, 0.9053, 8.589, 153.4, 0.006399,
    0.04904, 0.05373, 0.01587, 0.03003, 0.006193,
    25.38, 17.33, 184.6, 2019.0, 0.1622,
    0.6656, 0.7119, 0.2654, 0.4601, 0.1189
  ]
}
```

**Response:**

```json
{
  "request_id": "example-request-id",
  "prediction": "0",
  "probability": 0.99,
  "cached": false
}
```

The response values above are illustrative.

## Caching Strategy

Redis is used to cache prediction results based on a hash of the input features.

- **Cache Miss:** The model performs inference, the result is stored in PostgreSQL, and the response is cached in Redis.
- **Cache Hit:** The cached result is returned without running inference again.
- **TTL:** Cache expiration is configurable through `CACHE_TTL`.
- **Redis Failure:** Prediction requests can still be processed and stored in PostgreSQL when Redis is unavailable.

Cache hits do not create duplicate prediction-history records.

## Database & Migrations

PostgreSQL stores prediction history, including:

- Request ID
- Prediction result
- Prediction probability
- Creation timestamp

Alembic manages database schema changes.

Migrations can also be applied manually:

```bash
docker compose exec api alembic upgrade head
```

## Testing

Run the test suite locally after installing the project dependencies:

```bash
pytest -v
```

The project includes tests and integration checks for:

- Input validation
- Prediction responses
- Database persistence
- Cache behavior
- Redis failure tolerance
- Service integration

## Security & Configuration

The project follows several practical engineering practices:

- Environment-based configuration
- Secrets excluded from version control
- Non-root execution for the API container
- Input validation
- Docker health checks
- Persistent database and Redis volumes

**Note:** The default configuration is intended for local development and demonstration. Production deployments require appropriate secrets management, access controls, network security, and infrastructure hardening.

## Stopping the Application

Stop and remove the containers:

```bash
docker compose down
```

To also remove the persistent PostgreSQL and Redis volumes:

```bash
docker compose down -v
```

**Warning:** The `-v` option permanently removes the Compose-managed database and cache volumes.

## Future Improvements

- Background task processing
- Model monitoring and drift detection
- CI/CD automation
- Advanced observability and metrics
- Load testing and horizontal scaling
- Model versioning and deployment strategies

## License

This project is licensed under the **MIT License**.

You are free to use, modify, distribute, and sublicense this software, subject to the terms of the MIT License.

See the [LICENSE](LICENSE) file for the complete license text.
