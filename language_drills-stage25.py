# === Stage 25: Интервальные повторения ===
# Project: LanguageDrills
import datetime


def new_interval(step):
    return datetime.timedelta(days=step)


INTERVAL_STEPS = [1, 2, 4, 7, 14, 30, 60, 120, 365]


class IntervalState:
    def __init__(self, quality):
        self.quality = quality
        self.step = 0

    def due_date(self, base_date):
        return base_date + new_interval(INTERVAL_STEPS[min(self.step, len(INTERVAL_STEPS) - 1)])

    def record_correct(self):
        self.step += 1

    def record_wrong(self):
        self.step = 0


class IntervalScheduler:
    def __init__(self):
        self._db = {}

    def add(self, word, language, level):
        return IntervalState("new")

    def due(self, item, today=None):
        if today is None:
            today = datetime.date.today()
        return item.due_date(today)

    def review(self, item, today=None):
        if self.due(item, today) <= today:
            item.record_correct()
            return True
        return False

    def forget(self, item):
        item.record_wrong()
        return True

    def __contains__(self, item):
        return item in self._db
