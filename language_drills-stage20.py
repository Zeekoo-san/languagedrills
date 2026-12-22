# === Stage 20: Статусы записей ===
# Project: LanguageDrills
from enum import Enum


class WordStatus(Enum):
    NEW = "new"
    LEARNING = "learning"
    READY = "ready"
    REVIEW = "review"
    DORMANT = "dormant"
    MASTERED = "mastered"
    FORGOTTEN = "forgotten"


TRANSITIONS = {
    WordStatus.NEW: [WordStatus.LEARNING, WordStatus.FORGOTTEN],
    WordStatus.LEARNING: [WordStatus.NEW, WordStatus.READY, WordStatus.FORGOTTEN],
    WordStatus.READY: [WordStatus.LEARNING, WordStatus.REVIEW, WordStatus.FORGOTTEN],
    WordStatus.REVIEW: [WordStatus.READY, WordStatus.DORMANT, WordStatus.FORGOTTEN],
    WordStatus.DORMANT: [WordStatus.REVIEW, WordStatus.MASTERED, WordStatus.FORGOTTEN],
    WordStatus.MASTERED: [WordStatus.DORMANT, WordStatus.MASTERED, WordStatus.FORGOTTEN],
    WordStatus.FORGOTTEN: [WordStatus.NEW, WordStatus.LEARNING, WordStatus.DORMANT],
}


def is_transition_allowed(current, target):
    return target in TRANSITIONS.get(current, [])


def status_name(status):
    return status.value


def parse_status(text):
    for status in WordStatus:
        if status.value == text:
            return status
    return None
