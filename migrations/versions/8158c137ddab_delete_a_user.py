"""delete a user

Revision ID: 8158c137ddab
Revises: 33088dd06c50
Create Date: 2026-02-22 15:51:48.585789

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# ---- added by me ----- 
import sqlmodel
# ---- added by me ----- 

# revision identifiers, used by Alembic.
revision: str = '8158c137ddab'
down_revision: Union[str, Sequence[str], None] = '33088dd06c50'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute(
        "DELETE FROM authtable WHERE username = 'user4'"
    )


def downgrade() -> None:
    """Downgrade schema."""
    pass
