-- Sample data: combat quests
INSERT INTO quests (title, difficulty, reward_xp, quest_data) VALUES
(
    'Hunt the Goblins',
    'medium',
    150,
    '{"type": "combat", "enemy": "goblin", "kill_count": 10, "area": "dark_forest"}'::jsonb
),
(
    'Slay the Dragon',
    'legendary',
    1000,
    '{"type": "combat", "enemy": "dragon", "kill_count": 1, "area": "volcano_lair"}'::jsonb
),
(
    'Clear the Orc Camp',
    'hard',
    400,
    '{"type": "combat", "enemy": "orc", "kill_count": 20, "area": "northern_plains"}'::jsonb
);

-- Sample data: exploration quests
INSERT INTO quests (title, difficulty, reward_xp, quest_data) VALUES
(
    'Explore Ancient Ruins',
    'hard',
    300,
    '{"type": "exploration", "coordinates": {"x": 42.5, "y": 13.7}, "radius": 50, "markers": ["ruins", "cave"]}'::jsonb
),
(
    'Map the Forest',
    'easy',
    100,
    '{"type": "exploration", "coordinates": {"x": 15.0, "y": 28.3}, "radius": 200, "markers": ["forest", "river"]}'::jsonb
);

-- Sample data: crafting quests
INSERT INTO quests (title, difficulty, reward_xp, quest_data) VALUES
(
    'Forge the Blade',
    'medium',
    250,
    '{"type": "crafting", "items": [{"name": "iron_ingot", "quantity": 5}, {"name": "leather_strap", "quantity": 2}], "result": "iron_sword"}'::jsonb
),
(
    'Brew Healing Potions',
    'easy',
    80,
    '{"type": "crafting", "items": [{"name": "red_herb", "quantity": 3}, {"name": "water_flask", "quantity": 1}], "result": "health_potion", "quantity": 5}'::jsonb
);
