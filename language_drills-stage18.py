# === Stage 18: Слияние записей ===
# Project: LanguageDrills
from datetime import date


def merge_words(word1, word2, key):
    """Объединяет две записи 'слово' по одному полю и возвращает победителя.

    word1 и word2 - словари с полями: слово, язык, уровень, следующая дата.
    key - имя поля, по которому определяется победитель.
    Победителем считается запись с более высоким значением в выбранном поле.
    При равенстве значений побеждает первая переданная запись.
    """
    if key == "уровень":
        if word1[key] >= word2[key]:
            return word1
        return word2
    if key == "следующая дата":
        if word1[key] >= word2[key]:
            return word1
        return word2
    if key == "язык":
        if word1[key] > word2[key]:
            return word1
        return word2
    if key == "слово":
        if word1[key] >= word2[key]:
            return word1
        return word2
    raise ValueError("Неизвестное поле для сравнения: " + key)


def merge_words_best(word1, word2):
    """Объединяет две записи 'слово', выбирая лучшее значение для каждого поля.

    Для каждого поля из word1 и word2 выбирается лучшее значение.
    Победителем в поле 'уровень' и 'следующая дата' считается большее значение.
    В остальных полях победителем считается первое вхождение лучшего значения.
    """
    merged = {}
    merged["слово"] = word1["слово"]
    merged["язык"] = word1["язык"]
    merged["уровень"] = max(word1["уровень"], word2["уровень"])
    merged["следующая дата"] = max(word1["следующая дата"], word2["следующая дата"])
    return merged
