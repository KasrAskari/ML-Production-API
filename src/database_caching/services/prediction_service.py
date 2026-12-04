import json
import math
import uuid
import hashlib
import logging

from sqlalchemy.orm import Session

from database_caching.crud import create_prediction
from database_caching.cache import get_cache, set_cache
from database_caching.services.model_loader import get_model


logger = logging.getLogger(__name__)

EXPECTED_FEATURES = 30


def generate_cache_key(features: list[float]) -> str:
    serialized_features = json.dumps(
        features,
        separators=(",", ":"),
    )

    feature_hash = hashlib.sha256(
        serialized_features.encode("utf-8")
    ).hexdigest()

    return f"prediction:{feature_hash}"


def validate_features(features: list[float]) -> None:
    if len(features) != EXPECTED_FEATURES:
        raise ValueError(
            f"Expected {EXPECTED_FEATURES} features, "
            f"received {len(features)}."
        )

    if not all(
        math.isfinite(float(value))
        for value in features
    ):
        raise ValueError("Features must contain only finite numbers.")


def predict(
    db: Session,
    features: list[float],
) -> dict:
    validate_features(features)

    cache_key = generate_cache_key(features)

    cached_result = get_cache(cache_key)

    if cached_result is not None:
        logger.info("Prediction cache hit.")

        return {
            **cached_result,
            "cached": True,
        }

    logger.info("Prediction cache miss. Running model inference.")

    model = get_model()

    prediction_value = model.predict([features])[0]

    probabilities = model.predict_proba([features])[0]

    predicted_index = list(model.classes_).index(prediction_value)

    probability = float(probabilities[predicted_index])

    prediction_label = str(prediction_value)

    request_id = str(uuid.uuid4())

    db_record = create_prediction(
        db=db,
        request_id=request_id,
        prediction=prediction_label,
        probability=probability,
    )

    result = {
        "request_id": db_record.request_id,
        "prediction": db_record.prediction,
        "probability": db_record.probability,
        "cached": False,
    }

    set_cache(cache_key, result)

    logger.info(
        "Prediction completed successfully. Request ID: %s",
        request_id,
    )

    return result