from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from uuid import UUID

from app.db import get_db
from app.repositories.quest_repository import QuestRepository
from app.schemas.quest import QuestCreate, QuestResponse

app = FastAPI(
    title="PostgreSQL JSONB Guide",
    description="Esempio di utilizzo JSONB con FastAPI e SQLAlchemy",
    version="1.0.0"
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/quests/", response_model=QuestResponse)
async def create_quest(
    quest_in: QuestCreate,
    db: AsyncSession = Depends(get_db)
):
    from app.models.quest import Quest
    repo = QuestRepository(db)
    quest = Quest(
        title=quest_in.title,
        difficulty=quest_in.difficulty,
        reward_xp=quest_in.reward_xp,
        quest_data=quest_in.quest_data
    )
    db.add(quest)
    await db.flush()
    await db.refresh(quest)
    return quest


@app.get("/quests/", response_model=List[QuestResponse])
async def list_quests(
    db: AsyncSession = Depends(get_db)
):
    repo = QuestRepository(db)
    return await repo.list_all()


@app.get("/quests/by-type/{quest_type}", response_model=List[QuestResponse])
async def get_quests_by_type(
    quest_type: str,
    db: AsyncSession = Depends(get_db)
):
    repo = QuestRepository(db)
    return await repo.get_by_type(quest_type)


@app.get("/quests/{quest_id}", response_model=QuestResponse)
async def get_quest(
    quest_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    repo = QuestRepository(db)
    quest = await repo.get(quest_id)
    if not quest:
        raise HTTPException(404, "Quest not found")
    return quest
