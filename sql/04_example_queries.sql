-- =====================================================
-- ESEMPIO QUERY JSONB - PostgreSQL JSONB Guide
-- https://layerbylayer.dev/blog/postgresql-jsonb-guide
-- =====================================================

-- 1. Operatori di accesso
-- -> ritorna JSONB
SELECT quest_data->'coordinates' FROM quests;

-- ->> ritorna TEXT
SELECT quest_data->>'type' FROM quests;

-- #> accesso nested con path array
SELECT quest_data #> '{coordinates, x}' FROM quests;

-- #>> accesso nested come TEXT
SELECT quest_data #>> '{coordinates, x}' FROM quests;

-- 2. Operatori di ricerca

-- @> contiene
SELECT * FROM quests
WHERE quest_data @> '{"type": "combat"}';

-- ? chiave esiste
SELECT * FROM quests
WHERE quest_data ? 'enemy';

-- ?| almeno una chiave esiste
SELECT * FROM quests
WHERE quest_data ?| array['enemy', 'target'];

-- ?& tutte le chiavi esistono
SELECT * FROM quests
WHERE quest_data ?& array['type', 'enemy', 'kill_count'];

-- 3. Query pratiche

-- Tutte le combat quest
SELECT * FROM quests
WHERE quest_data @> '{"type": "combat"}';

-- Quest con nemico specifico
SELECT * FROM quests
WHERE quest_data->>'enemy' = 'goblin';

-- Quest con coordinate specifiche
SELECT * FROM quests
WHERE quest_data->'coordinates'->>'x' = '42.5';

-- Conta quest per tipo
SELECT
    quest_data->>'type' as quest_type,
    COUNT(*) as total
FROM quests
GROUP BY quest_data->>'type';

-- 4. Query avanzate

-- Combat quest con goblin
SELECT
    id,
    title,
    quest_data->>'enemy' as enemy,
    (quest_data->>'kill_count')::int as kills_needed
FROM quests
WHERE quest_data @> '{"type": "combat", "enemy": "goblin"}';

-- Quest exploration nell'area specifica
SELECT
    id,
    title,
    quest_data->'coordinates' as coords
FROM quests
WHERE quest_data @> '{"type": "exploration"}'
  AND (quest_data->'coordinates'->>'x')::float BETWEEN 40 AND 50
  AND (quest_data->'coordinates'->>'y')::float BETWEEN 10 AND 20;

-- Quest con item specifico richiesto
SELECT
    id,
    title,
    quest_data->'items' as required_items
FROM quests
WHERE quest_data->'items' @> '[{"name": "iron_ingot"}]';

-- Aggregate: conta nemici per tipo
SELECT
    quest_data->>'enemy' as enemy_type,
    COUNT(*) as quest_count,
    AVG((quest_data->>'kill_count')::int) as avg_kills
FROM quests
WHERE quest_data->>'type' = 'combat'
GROUP BY quest_data->>'enemy'
ORDER BY quest_count DESC;

-- 5. Update JSONB

-- Update singolo campo
UPDATE quests
SET quest_data = jsonb_set(
    quest_data,
    '{kill_count}',
    '15'::jsonb
)
WHERE quest_data->>'enemy' = 'goblin';

-- Aggiungi nuovo campo
UPDATE quests
SET quest_data = quest_data || '{"bonus_xp": 50}'::jsonb
WHERE difficulty = 'hard';

-- Rimuovi campo
UPDATE quests
SET quest_data = quest_data - 'old_field'
WHERE quest_data ? 'old_field';

-- Aggiungi elemento ad array
UPDATE quests
SET quest_data = jsonb_set(
    quest_data,
    '{markers}',
    (quest_data->'markers')::jsonb || '["new_marker"]'::jsonb
)
WHERE quest_data->>'type' = 'exploration';

-- 6. Performance benchmark data (100k rows)
INSERT INTO quests (title, difficulty, reward_xp, quest_data)
SELECT
    'Quest ' || i,
    (ARRAY['easy','medium','hard','legendary'])[1 + (random() * 3)::int],
    (random() * 500)::int + 50,
    jsonb_build_object(
        'type', (ARRAY['combat','exploration','crafting'])[1 + (random() * 2)::int],
        'enemy', (ARRAY['goblin','orc','dragon'])[1 + (random() * 2)::int],
        'kill_count', (random() * 20)::int + 5
    )
FROM generate_series(1, 100000) i;
