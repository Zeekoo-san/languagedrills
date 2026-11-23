# === Stage 9: Фильтрация записей ===
# Project: LanguageDrills
from datetime import date


def filter_words_by_language(words, language):
    return [word for word in words if word["language"] == language]


def filter_words_by_date_range(words, start_date, end_date):
    return [
        word
        for word in words
        if start_date <= word["next_review"] <= end_date
    ]


def filter_words_by_language_and_date_range(words, language, start_date, end_date):
    filtered_by_language = filter_words_by_language(words, language)
    return filter_words_by_date_range(filtered_by_language, start_date, end_date)


def filter_words(words, language=None, start_date=None, end_date=None):
    if language is not None:
        words = filter_words_by_language(words, language)
    if start_date is not None:
        words = filter_words_by_date_range(words, start_date, end_date)
    return words


def find_next_review_date(days_from_now):
    today = date.today()
    return today + __import__("datetime").timedelta(days=days_from_now)
