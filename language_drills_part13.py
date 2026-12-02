# === Stage 13: Теги ===
# Project: LanguageDrills
from datetime import date
from typing import List, Optional


class Tag:
    def __init__(self, name: str):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, Tag) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __repr__(self):
        return f"Tag({self.name!r})"


class Word:
    def __init__(self, word: str, language: str, level: str, next_review: Optional[date]):
        self.word = word
        self.language = language
        self.level = level
        self.next_review = next_review
        self.tags: set = set()

    def add_tag(self, tag: Tag):
        if tag not in self.tags:
            self.tags.add(tag)

    def remove_tag(self, tag: Tag):
        self.tags.discard(tag)

    def has_tag(self, tag: Tag) -> bool:
        return tag in self.tags

    def add_tags(self, tags: List[Tag]):
        for tag in tags:
            self.add_tag(tag)

    def remove_tags(self, tags: List[Tag]):
        for tag in tags:
            self.remove_tag(tag)

    def __repr__(self):
        return (
            f"Word(word={self.word!r}, language={self.language!r}, "
            f"level={self.level!r}, next_review={self.next_review!r}, "
            f"tags={sorted(self.tags, key=lambda t: t.name)!r})"
        )


def find_by_tag(words: List[Word], tag: Tag) -> List[Word]:
    return [word for word in words if word.has_tag(tag)]


def search_by_tag_name(words: List[Word], name: str) -> List[Word]:
    return find_by_tag(words, Tag(name))


def add_word(word: Word, tag: Tag) -> None:
    word.add_tag(tag)


def remove_word(word: Word, tag: Tag) -> None:
    word.remove_tag(tag)


if __name__ == "__main__":
    english_hello = Word("hello", "en", "beginner", date(2025, 1, 10))
    russian_hello = Word("привет", "ru", "beginner", date(2025, 1, 12))
    greeting_tag = Tag("greeting")

    add_word(english_hello, greeting_tag)
    add_word(russian_hello, greeting_tag)

    print(english_hello)
    print(russian_hello)

    found = search_by_tag_name([english_hello, russian_hello], "greeting")
    print([w.word for w in found])

    remove_word(russian_hello, greeting_tag)
    print([w.word for w in find_by_tag([english_hello, russian_hello], greeting_tag)])
