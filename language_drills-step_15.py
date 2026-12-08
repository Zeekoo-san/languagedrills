# === Stage 15: Постраничный вывод ===
# Project: LanguageDrills
from typing import List


class Pagination:
    def __init__(self, total: int, page_size: int, page: int = 1):
        if page_size <= 0:
            raise ValueError("Размер страницы должен быть больше нуля")
        self.total = total
        self.page_size = page_size
        self.page = max(1, page)

    @property
    def pages(self) -> int:
        if self.total == 0:
            return 0
        return (self.total + self.page_size - 1) // self.page_size

    @property
    def has_next(self) -> bool:
        return self.page < self.pages

    @property
    def has_prev(self) -> bool:
        return self.page > 1

    def slice_words(self, words: List) -> List:
        start = (self.page - 1) * self.page_size
        return words[start:start + self.page_size]

    def __str__(self) -> str:
        return (
            f"Страница {self.page} из {self.pages} "
            f"(всего {self.total}, по {self.page_size} за раз)"
        )
