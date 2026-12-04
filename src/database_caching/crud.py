from sqlalchemy.orm import Session

from database_caching.models import PredictionHistory


def create_prediction(
    db: Session,
    request_id: str,
    prediction: str,
    probability: float,
) -> PredictionHistory:
    db_prediction = PredictionHistory(
        request_id=request_id,
        prediction=prediction,
        probability=probability)

    try:
        db.add(db_prediction)
        db.commit()
        db.refresh(db_prediction)
        return db_prediction
    except Exception:
        db.rollback()
        raise


def get_prediction(
    db: Session,
    request_id: str,
) -> PredictionHistory | None:
    return (
        db.query(PredictionHistory)
        .filter(PredictionHistory.request_id == request_id)
        .first())


def get_all_predictions(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[PredictionHistory]:
    return (
        db.query(PredictionHistory)
        .order_by(PredictionHistory.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all())


def update_prediction(
    db: Session,
    request_id: str,
    prediction: str | None = None,
    probability: float | None = None,
) -> PredictionHistory | None:
    db_prediction = get_prediction(db, request_id)

    if db_prediction is None:
        return None

    if prediction is not None:
        db_prediction.prediction = prediction

    if probability is not None:
        db_prediction.probability = probability

    try:
        db.commit()
        db.refresh(db_prediction)
        return db_prediction
    except Exception:
        db.rollback()
        raise


def delete_prediction(
    db: Session,
    request_id: str,
) -> bool:
    db_prediction = get_prediction(db, request_id)

    if db_prediction is None:
        return False

    try:
        db.delete(db_prediction)
        db.commit()
        return True
    except Exception:
        db.rollback()
        raise