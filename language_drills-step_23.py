# === Stage 23: Просмотр истории ===
# Project: LanguageDrills
def format_word_history(word: dict) -> str:
    """Формирует компактное представление истории одной записи «слово»."""
    if not word:
        return "Запись не найдена"

    lines = [f"{word.get('слово', '')} | {word.get('язык', '')} | уровень {word.get('уровень', '')}"]

    reviews = word.get("повторы", [])
    if reviews:
        entries = []
        for review in reviews:
            entry = f"{str(review.get('дата', ''))} | {review.get('тип', '')}"
            if review.get("правильно", False):
                entry += " верно"
            else:
                entry += " ошибка"
            entries.append(entry)
        lines.append("повторы: " + " | ".join(entries))

    next_date = word.get("следующая дата")
    if next_date is not None:
        lines.append(f"следующее повторение: {next_date}")

    return "\n".join(lines)
