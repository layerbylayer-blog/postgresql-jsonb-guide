from typing import List, Any, Optional


def jsonb_merge(original: dict, updates: dict) -> dict:
    """Merge sicuro di JSONB nested."""
    result = original.copy()

    for key, value in updates.items():
        if isinstance(value, dict) and key in result:
            result[key] = jsonb_merge(result[key], value)
        else:
            result[key] = value

    return result


def jsonb_get_nested(data: dict, path: List[str], default: Any = None) -> Any:
    """Safe nested access."""
    current = data
    for key in path:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current


# Usage examples
if __name__ == "__main__":
    quest_data = {"coordinates": {"x": 42, "y": 13}}
    x = jsonb_get_nested(quest_data, ['coordinates', 'x'], default=0)
    print(f"x coordinate: {x}")

    original = {"type": "combat", "enemy": "goblin", "stats": {"hp": 100}}
    updates = {"stats": {"hp": 150, "damage": 20}, "area": "forest"}
    merged = jsonb_merge(original, updates)
    print(f"merged: {merged}")
