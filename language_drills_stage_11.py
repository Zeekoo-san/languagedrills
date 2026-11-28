# === Stage 11: Текстовый поиск ===
# Project: LanguageDrills
import re


def find_matches(text, query):
    """Return list of (start, end) spans where query occurs in text (case-insensitive)."""
    if not text or not query:
        return []
    return list(re.finditer(re.escape(query), text, flags=re.IGNORECASE))


def highlight_matches(line, query):
    """Return a new string with every occurrence of query highlighted."""
    if not line or not query:
        return line
    spans = find_matches(line, query)
    if not spans:
        return line

    def _build(match):
        return f"<mark>{match.group(0)}</mark>"

    result = re.sub(
        "|".join(f"(?P<seg>{re.escape(seg)})" for _, seg in spans),
        _build,
        line,
        flags=re.IGNORECASE,
    )
    return result


def search_words(words, query):
    """Return list of words whose 'word' field matches query (case-insensitive)."""
    if not query:
        return []
    lowered = query.lower()
    return [w for w in words if w.get("word", "").lower() == lowered]


if __name__ == "__main__":
    words = [
        {"word": "Hello", "language": "en", "level": 1, "next_review": "2025-01-01"},
        {"word": "hello world", "language": "en", "level": 2, "next_review": "2025-01-05"},
        {"word": "Привет мир", "language": "ru", "level": 1, "next_review": "2025-01-03"},
    ]
    query = "HELLO"
    matches = search_words(words, query)
    for m in matches:
        print(highlight_matches(m["word"], query))
