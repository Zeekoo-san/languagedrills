# === Stage 24: Недельный отчёт ===
# Project: LanguageDrills
from datetime import date


def _iso(d):
    return d.isoformat() if isinstance(d, date) else str(d)


def weekly_report(records, start=None, end=None):
    if start is None:
        start = date.today() - __import__("datetime").timedelta(days=6)
    if end is None:
        end = date.today()

    rows = [r for r in records if start <= _parse(r.get("next_date", r.get("date"))) <= end]
    if not rows:
        return "Отчёт за неделю: нет данных.\n"

    words = [r for r in rows if "word" in r]
    reviews = [r for r in rows if "review" in r]

    total_words = len(words)
    total_reviews = len(reviews)
    unique_words = len({w["word"] for w in words})
    unique_reviews = len({rev["review_id"] for rev in reviews})

    lines = [
        "Недельный отчёт LanguageDrills",
        "================================",
        f"Период: {_iso(start)} — {_iso(end)}",
        "",
        "Слова:",
        f"  Введено:  {total_words}",
        f"  Уникальных: {unique_words}",
        "",
        "Повторы:",
        f"  Выполнено:  {total_reviews}",
        f"  Уникальных: {unique_reviews}",
        "",
        "Всего записей: " + str(total_words + total_reviews),
    ]
    return "\n".join(lines) + "\n"


def _parse(value):
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            pass
    return None
