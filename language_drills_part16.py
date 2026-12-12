# === Stage 16: Быстрые фильтры ===
# Project: LanguageDrills
from datetime import date


def is_today(record, today):
    return record["next_date"] == today


def is_this_week(record, today):
    return record["next_date"] <= today and record["next_date"] > today - _week_span(today)


def is_overdue(record, today):
    return record["next_date"] < today


def _week_span(today):
    return date(today.year, today.month, today.day) - date(today.year, today.month, today.day - 7)


def filter_records(records, today, mode):
    if mode == "today":
        return [r for r in records if is_today(r, today)]
    if mode == "this_week":
        return [r for r in records if is_this_week(r, today)]
    if mode == "overdue":
        return [r for r in records if is_overdue(r, today)]
    return records
