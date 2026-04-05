from pydantic import BaseModel, Field, ConfigDict, field_validator
from typing import Optional, Dict, Any, List
from uuid import UUID
from datetime import datetime


class QuestCreate(BaseModel):
    title: str = Field(..., max_length=100)
    difficulty: str = Field(..., pattern="^(easy|medium|hard|legendary)$")
    reward_xp: int = Field(..., gt=0)
    quest_data: Dict[str, Any] = Field(default_factory=dict)

    @field_validator('quest_data')
    @classmethod
    def validate_quest_data(cls, v):
        """Valida struttura JSONB."""
        quest_type = v.get('type')

        if quest_type == 'combat':
            required = ['enemy', 'kill_count']
        elif quest_type == 'exploration':
            required = ['coordinates', 'radius']
        elif quest_type == 'crafting':
            required = ['items']
        elif quest_type is None:
            return v
        else:
            raise ValueError(f"Unknown quest type: {quest_type}")

        for field in required:
            if field not in v:
                raise ValueError(f"Missing required field: {field}")

        return v

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Hunt the Goblins",
                "difficulty": "medium",
                "reward_xp": 150,
                "quest_data": {
                    "type": "combat",
                    "enemy": "goblin",
                    "kill_count": 10
                }
            }
        }
    )


class QuestResponse(BaseModel):
    id: UUID
    title: str
    difficulty: str
    reward_xp: int
    quest_data: Dict[str, Any]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CombatQuestData(BaseModel):
    type: str = "combat"
    enemy: str
    kill_count: int
    area: Optional[str] = None


class ExplorationQuestData(BaseModel):
    type: str = "exploration"
    coordinates: Dict[str, float]  # {"x": 42.5, "y": 13.7}
    radius: int
    markers: List[str] = []
