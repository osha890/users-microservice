"""add role to users

Revision ID: 4c1a71e518da
Revises: a256ac4ac345
Create Date: 2025-09-11 11:39:43.000800

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "4c1a71e518da"
down_revision: Union[str, Sequence[str], None] = "a256ac4ac345"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "user",
        sa.Column("role", sa.String(), server_default="buyer", nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("user", "role")
