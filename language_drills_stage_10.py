# === Stage 10: Сортировка записей ===
# Project: LanguageDrills
from datetime import datetime


def _default_sort_key(record):
    return (record["created_at"], record["word"])


def sort_words_by_word(records, reverse=False):
    return sorted(
        records,
        key=lambda r: r["word"],
        reverse=reverse,
    )


def sort_words_by_created(records, reverse=False):
    return sorted(
        records,
        key=_default_sort_key,
        reverse=reverse,
    )


def sort_words(records, by="word", reverse=False):
    if by == "word":
        return sort_words_by_word(records, reverse=reverse)
    if by == "created":
        return sort_words_by_created(records, reverse=reverse)
    raise ValueError("Неизвестный ключ сортировки: %r" % by)
