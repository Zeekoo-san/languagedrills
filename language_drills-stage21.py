# === Stage 21: Смена статуса ===
# Project: LanguageDrills
from datetime import date


class WordStatusError(Exception):
    pass


class Word:
    def __init__(self, word, language, level):
        self.word = word
        self.language = language
        self.level = level
        self.next_review_date = None

    def change_status(self, new_status, reason=None):
        if new_status not in self._valid_transitions():
            raise WordStatusError(
                f"Недопустимый переход для уровня {self.level}: {new_status}"
            )
        self.next_review_date = self._next_date(new_status)
        if reason:
            self.reason = reason
        return self.next_review_date

    def _valid_transitions(self):
        return {
            "new": {"learned", "abandoned", "unknown"},
            "learned": {"known", "abandoned"},
            "known": {"known", "abandoned"},
            "abandoned": set(),
            "unknown": {"learned", "abandoned"},
        }

    def _next_date(self, status):
        if status in ("learned", "known"):
            return date.today()
        if status == "abandoned":
            return None
        return self.next_review_date
