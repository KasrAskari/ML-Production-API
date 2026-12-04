"""Add created_at index to prediction history."""

from typing import Sequence, Union

from alembic import op


revision: str = "8c4f1a7b9d20"
down_revision: Union[str, Sequence[str], None] = "2d5b27d3e65a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_index(
        "ix_prediction_history_created_at",
        "prediction_history",
        ["created_at"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        "ix_prediction_history_created_at",
        table_name="prediction_history",
    )