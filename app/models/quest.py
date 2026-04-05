from sqlalchemy import Column, String, Integer, DateTime, func
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import DeclarativeBase
from typing import Optional, Dict


class Base(DeclarativeBase):
    pass


class Quest(Base):
    __tablename__ = 'quests'

    id = Column(UUID(as_uuid=True), primary_key=True, server_default=func.gen_random_uuid())
    title = Column(String(100), nullable=False)
    difficulty = Column(String(20), nullable=False)
    reward_xp = Column(Integer, nullable=False)

    # JSONB column con default
    quest_data = Column(JSONB, nullable=False, server_default='{}')

    created_at = Column(DateTime, server_default=func.now())

    @property
    def enemy(self) -> Optional[str]:
        """Type-safe access to enemy field."""
        if self.quest_data.get('type') == 'combat':
            return self.quest_data.get('enemy')
        return None

    @property
    def coordinates(self) -> Optional[Dict[str, float]]:
        """Type-safe access to coordinates."""
        if self.quest_data.get('type') == 'exploration':
            return self.quest_data.get('coordinates')
        return None
