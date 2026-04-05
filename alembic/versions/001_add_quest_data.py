"""add quest_data JSONB column

Revision ID: 001
Revises:
Create Date: 2025-01-22

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB

# revision identifiers
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # Create quests table
    op.create_table(
        'quests',
        sa.Column('id', sa.UUID(), server_default=sa.text('gen_random_uuid()'), primary_key=True),
        sa.Column('title', sa.String(100), nullable=False),
        sa.Column('difficulty', sa.String(20), nullable=False),
        sa.Column('reward_xp', sa.Integer(), nullable=False),
        sa.Column('quest_data', JSONB(), nullable=False, server_default='{}'),
        sa.Column('created_at', sa.DateTime(), server_default=sa.text('NOW()')),
    )

    # GIN index per JSONB queries veloci
    op.execute("""
        CREATE INDEX idx_quests_data
        ON quests USING GIN (quest_data)
    """)

    # Index su tipo quest (query frequente)
    op.execute("""
        CREATE INDEX idx_quest_type
        ON quests ((quest_data->>'type'))
    """)


def downgrade():
    op.drop_table('quests')
