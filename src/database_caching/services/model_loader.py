import os
import logging
from pathlib import Path

import joblib

logger = logging.getLogger(__name__)

MODEL_PATH = Path(
    os.getenv(
        "MODEL_PATH",
        Path.cwd() / "artifacts" / "model.joblib",
    )
)

_model = None


def load_model():
    global _model

    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model file not found: {MODEL_PATH}"
            )

        logger.info("Loading ML model from %s", MODEL_PATH)

        _model = joblib.load(MODEL_PATH)

        logger.info("ML model loaded successfully.")

    return _model


def get_model():
    return load_model()