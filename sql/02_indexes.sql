-- GIN index generale (per tutti gli operatori JSONB)
CREATE INDEX IF NOT EXISTS idx_quests_data_gin ON quests USING GIN (quest_data);

-- Index su path specifico (piu veloce per query ripetitive)
CREATE INDEX IF NOT EXISTS idx_quest_type ON quests ((quest_data->>'type'));
CREATE INDEX IF NOT EXISTS idx_quest_enemy ON quests ((quest_data->>'enemy'));

-- Index con jsonb_path_ops (piu piccolo, solo @> operator)
CREATE INDEX IF NOT EXISTS idx_quests_data_ops ON quests
USING GIN (quest_data jsonb_path_ops);

-- Expression index per kill_count come intero
CREATE INDEX IF NOT EXISTS idx_kill_count ON quests (
    ((quest_data->>'kill_count')::int)
) WHERE quest_data->>'type' = 'combat';
