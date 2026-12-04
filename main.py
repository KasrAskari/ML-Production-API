import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database_caching.api.routes import router
from database_caching.cache import close_redis_connection


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.getLogger(__name__).info(
        "Starting AI Prediction API..."
        )

    yield

    logging.getLogger(__name__).info(
        "Shutting down AI Prediction API..."
        )

    close_redis_connection()


app = FastAPI(
    title="AI Prediction API",
    description=(
        "Production-ready machine learning prediction service "
        "with PostgreSQL and Redis."
    ),
    version="1.0.0",
    lifespan=lifespan)

app.include_router(router)