"""create phone number column in users table

Revision ID: 3443c4117afd
Revises: 
Create Date: 2026-12-29 11:52:27.453085

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3443c4117afd'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("users", sa.Column("phone_number", sa.String(), nullable=True))
 

def downgrade() -> None:
    op.drop_column("users", "phone_number")