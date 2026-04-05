-- Create quests table with JSONB column
CREATE TABLE IF NOT EXISTS quests (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(100) NOT NULL,
    difficulty VARCHAR(20) NOT NULL,
    reward_xp INTEGER NOT NULL,

    -- JSONB column per attributi custom
    quest_data JSONB NOT NULL DEFAULT '{}'::jsonb,

    created_at TIMESTAMP DEFAULT NOW()
);
