"""add engine_type to cars

Revision ID: 13b2d876edfa
Revises: 
Create Date: 2026-02-09 20:53:38.456447

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '13b2d876edfa'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "cars",
        sa.Column("engine_type", sa.String(length=20), nullable=True),
    )

    op.execute(
        "UPDATE cars SET engine_type = 'petrol' WHERE engine_type IS NULL"
    )

    op.alter_column(
        "cars",
        "engine_type",
        existing_type=sa.String(length=20),
        nullable=False,
    )

def downgrade() -> None:
    op.drop_column("cars", "engine_type")
