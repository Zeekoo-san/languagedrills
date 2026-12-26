# === Stage 22: История изменений ===
# Project: LanguageDrills
from datetime import datetime


class Change:
    def __init__(self, field, value, old_value):
        self.field = field
        self.value = value
        self.old_value = old_value
        self.timestamp = datetime.now()

    def description(self):
        old = self.old_value
        new = self.value
        if old == new:
            return f"{self.field} (без изменений)"
        return f"{self.field}: {old} -> {new}"

    def __str__(self):
        return f"[{self.timestamp:%Y-%m-%d %H:%M:%S}] {self.description()}"


class History:
    def __init__(self):
        self.changes = []

    def record(self, field, value, old_value=None):
        if old_value is None:
            old_value = self.current(field)
        self.changes.append(Change(field, value, old_value))

    def current(self, field):
        if not self.changes:
            return None
        return self.changes[-1].value

    def summary(self):
        return "\n".join(str(c) for c in self.changes)


class Word:
    def __init__(self, word, language, level):
        self.word = word
        self.language = language
        self.level = level
        self.next_review_date = None
        self.history = History()

    def update_word(self, new_value):
        old = self.word
        self.word = new_value
        self.history.record("word", new_value, old)

    def update_language(self, new_language):
        old = self.language
        self.language = new_language
        self.history.record("language", new_language, old)

    def update_level(self, new_level):
        old = self.level
        self.level = new_level
        self.history.record("level", new_level, old)

    def update_next_review(self, new_date):
        old = self.next_review_date
        self.next_review_date = new_date
        self.history.record("next_review_date", new_date, old)

    def change_count(self):
        return len(self.history.changes)
