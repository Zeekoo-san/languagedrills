# === Stage 14: Группировка ===
# Project: LanguageDrills
from collections import Counter


def group_words_by_language(words):
    counts = Counter(word["язык"] for word in words)
    return dict(sorted(counts.items(), key=lambda item: item[0]))


def summarize_language_groups(words):
    total = len(words)
    groups = group_words_by_language(words)
    summary = []
    for language, count in groups.items():
        summary.append((language, count, count / total * 100))
    return summary
