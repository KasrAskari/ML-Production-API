"""Create prediction history table."""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "2d5b27d3e65a"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "prediction_history",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("request_id", sa.String(length=36), nullable=False),
        sa.Column("prediction", sa.String(length=50), nullable=False),
        sa.Column("probability", sa.Float(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id")
    )

    op.create_index(
        "ix_prediction_history_id",
        "prediction_history",
        ["id"],
        unique=False
    )

    op.create_index(
        "ix_prediction_history_request_id",
        "prediction_history",
        ["request_id"],
        unique=True
    )


def downgrade() -> None:
    op.drop_index(
        "ix_prediction_history_request_id",
        table_name="prediction_history"
    )

    op.drop_index(
        "ix_prediction_history_id",
        table_name="prediction_history"
    )

    op.drop_table("prediction_history")