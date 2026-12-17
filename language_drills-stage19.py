# === Stage 19: Массовое обновление ===
# Project: LanguageDrills
from datetime import date


def preview_changes(words, conditions, new_value):
    matching = [item for item in words if matches(item, conditions)]
    return [
        {
            "index": i,
            "word": item["word"],
            "language": item["language"],
            "level": item["level"],
            "new_value": new_value,
        }
        for i, item in enumerate(matching, start=1)
    ]


def matches(word, conditions):
    for key, value in conditions.items():
        if word.get(key) != value:
            return False
    return True


def apply_changes(words, conditions, new_value):
    count = 0
    for word in words:
        if matches(word, conditions):
            word["word"] = new_value
            count += 1
    return count
