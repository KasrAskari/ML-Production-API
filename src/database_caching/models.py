from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    Index,
    Integer,
    String,
)

from database_caching.database import Base


class PredictionHistory(Base):
    __tablename__ = "prediction_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    request_id = Column(
        String(36),
        unique=True,
        nullable=False,
        index=True,
    )

    prediction = Column(
        String(50),
        nullable=False,
    )

    probability = Column(
        Float,
        nullable=False,
    )

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    __table_args__ = (
        Index(
            "ix_prediction_history_created_at",
            "created_at",
        ),
    )