import logging

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import APIRouter, Depends, HTTPException, Query, status

from database_caching.api.schemas import (
    HealthResponse,
    PredictionHistoryResponse,
    PredictionRequest,
    PredictionResponse)

from database_caching.cache import check_redis_connection
from database_caching.database import (
    check_database_connection,
    get_db)

from database_caching.crud import get_all_predictions
from database_caching.services.model_loader import get_model
from database_caching.services.prediction_service import predict


logger = logging.getLogger(__name__)

router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
)
def health_check():
    try:
        get_model()
        model_loaded = True
    except Exception:
        logger.exception("Model health check failed.")
        model_loaded = False

    database_connected = check_database_connection()
    redis_connected = check_redis_connection()

    is_healthy = (
        model_loaded
        and database_connected
        and redis_connected
    )

    return HealthResponse(
        status="healthy" if is_healthy else "degraded",
        model_loaded=model_loaded,
        database_connected=database_connected,
        redis_connected=redis_connected,
    )


@router.post(
    "/predict",
    response_model=PredictionResponse,
)
def create_prediction_endpoint(
    request: PredictionRequest,
    db: Session = Depends(get_db),
):
    try:
        result = predict(
            db=db,
            features=request.features,
        )

        return PredictionResponse(**result)

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc

    except SQLAlchemyError as exc:
        logger.exception("Database operation failed during prediction.")

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database operation failed.",
        ) from exc

    except Exception as exc:
        logger.exception("Prediction request failed.")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Prediction could not be completed.",
        ) from exc


@router.get(
    "/predictions",
    response_model=list[PredictionHistoryResponse],
)
def get_prediction_history(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    try:
        return get_all_predictions(
            db=db,
            skip=skip,
            limit=limit,
        )

    except SQLAlchemyError as exc:
        logger.exception("Failed to retrieve prediction history.")

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Could not retrieve prediction history.",
        ) from exc