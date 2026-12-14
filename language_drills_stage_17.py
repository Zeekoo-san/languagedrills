# === Stage 17: Поиск дубликатов ===
# Project: LanguageDrills
def normalize(text: str) -> str:
    if not text:
        return ""
    normalized = text.strip().lower()
    return re.sub(r"[^a-zа-яё0-9\s]", " ", normalized).strip()


def normalize_word(word: str, language: str, level: str) -> tuple:
    return (
        normalize(word),
        normalize(language),
        normalize(level),
    )


def find_duplicate_words(words: list) -> list:
    duplicates = []
    seen = {}

    for item in words:
        normalized = normalize_word(item["word"], item["language"], item["level"])
        index = tuple(normalized)
        if index in seen:
            duplicates.append((
                seen[index],
                words.index(item),
                normalized,
            ))
        else:
            seen[index] = words.index(item)

    return duplicates
