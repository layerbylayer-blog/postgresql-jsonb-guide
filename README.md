# postgresql-jsonb-guide

Codice completo dell'articolo **"PostgreSQL JSONB: Schema Flessibile senza Migrazioni"** pubblicato su [layerbylayer.dev](https://layerbylayer.dev).

## Articolo
→ [Leggi l'articolo completo](https://layerbylayer.dev/blog/postgresql-jsonb-guide)

## Quick Start

```bash
git clone https://github.com/layerbylayer-blog/postgresql-jsonb-guide
cd postgresql-jsonb-guide
cp .env.example .env
# edit .env with your values
docker-compose up -d
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Struttura

- `app/models/quest.py` — Quest SQLAlchemy model con colonna JSONB
- `app/repositories/quest_repository.py` — QuestRepository con query JSONB
- `app/schemas/quest.py` — Schemi Pydantic con validazione JSONB
- `app/utils/jsonb_helpers.py` — Utility: jsonb_merge, jsonb_get_nested
- `sql/01_create_tables.sql` — CREATE TABLE con colonna JSONB
- `sql/02_indexes.sql` — GIN indexes per performance
- `sql/03_sample_data.sql` — Dati di esempio (combat, exploration, crafting)
- `sql/04_example_queries.sql` — Tutti gli esempi di query dall'articolo
- `alembic/versions/001_add_quest_data.py` — Migration Alembic

## Tipi Quest

```python
# Combat quest
quest_data = {"type": "combat", "enemy": "goblin", "kill_count": 10}

# Exploration quest
quest_data = {"type": "exploration", "coordinates": {"x": 42.5, "y": 13.7}, "radius": 50}

# Crafting quest
quest_data = {"type": "crafting", "items": [{"name": "iron_ingot", "quantity": 5}]}
```
