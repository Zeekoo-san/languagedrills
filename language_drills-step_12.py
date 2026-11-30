# === Stage 12: Поиск по нескольким словам ===
# Project: LanguageDrills
def find_words(search, items, exclude_prefix="-"):
    """Поиск слов по нескольким терминам с поддержкой исключений.

    Термины разделяются пробелами. Термин, начинающийся с префикса
    исключения, отфильтровывает записи, совпадающие с ним. Остальные
    термины объединяются в одно регулярное выражение (регистронезависимо).
    """
    import re

    if not search:
        return list(items)

    terms = [t for t in search.split() if t]

    if exclude_prefix and any(
        t.startswith(exclude_prefix) for t in terms
    ):
        exclude_terms = [
            t[len(exclude_prefix):] for t in terms if t.startswith(exclude_prefix)
        ]
        include_terms = [t for t in terms if not t.startswith(exclude_prefix)]
    else:
        exclude_terms = []
        include_terms = terms

    if not include_terms:
        return []

    include_pattern = re.escape("|".join(include_terms))
    include_regex = re.compile(include_pattern, re.IGNORECASE)

    exclude_patterns = [
        re.compile(re.escape(term), re.IGNORECASE) for term in exclude_terms
    ]

    results = []
    for item in items:
        if not include_regex.search(str(item)):
            continue
        if any(pattern.search(str(item)) for pattern in exclude_patterns):
            continue
        results.append(item)

    return results


def find_words_example():
    """Пример использования для учебных целей."""
    sample = [
        {"word": "apple", "language": "en"},
        {"word": "banana", "language": "en"},
        {"word": "яблоко", "language": "ru"},
        {"word": "банан", "language": "ru"},
    ]
    found = find_words("apple banana", sample)
    return found


if __name__ == "__main__":
    print(find_words_example())
