from typing import List, Optional
from uuid import UUID
from sqlalchemy import select, cast
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.quest import Quest


class BaseRepository:
    def __init__(self, session: AsyncSession, model):
        self.session = session
        self.model = model

    async def get(self, id: UUID):
        result = await self.session.execute(
            select(self.model).where(self.model.id == id)
        )
        return result.scalar_one_or_none()


class QuestRepository(BaseRepository):

    def __init__(self, session: AsyncSession):
        super().__init__(session, Quest)

    async def get_by_type(self, quest_type: str) -> List[Quest]:
        """Find quests by type usando @> operator."""
        result = await self.session.execute(
            select(Quest).where(
                Quest.quest_data.op('@>')(cast({'type': quest_type}, JSONB))
            )
        )
        return list(result.scalars().all())

    async def get_combat_quests(self, enemy: str) -> List[Quest]:
        """Combat quests con nemico specifico."""
        result = await self.session.execute(
            select(Quest).where(
                Quest.quest_data['enemy'].astext == enemy
            )
        )
        return list(result.scalars().all())

    async def get_in_area(
        self,
        min_x: float,
        max_x: float,
        min_y: float,
        max_y: float
    ) -> List[Quest]:
        """Exploration quests in area geografica."""
        from sqlalchemy import Float
        result = await self.session.execute(
            select(Quest).where(
                Quest.quest_data['coordinates']['x'].astext.cast(Float).between(min_x, max_x),
                Quest.quest_data['coordinates']['y'].astext.cast(Float).between(min_y, max_y)
            )
        )
        return list(result.scalars().all())

    async def update_quest_data(
        self,
        quest_id: UUID,
        updates: dict
    ) -> Optional[Quest]:
        """Update partial JSONB data."""
        quest = await self.get(quest_id)
        if not quest:
            return None

        # Merge updates nel JSONB esistente
        current_data = quest.quest_data or {}
        quest.quest_data = {**current_data, **updates}

        await self.session.flush()
        return quest

    async def list_all(self, limit: int = 100) -> List[Quest]:
        """List all quests."""
        result = await self.session.execute(
            select(Quest).limit(limit)
        )
        return list(result.scalars().all())
