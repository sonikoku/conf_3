def long_words_upper(words: list[str]) -> list[str]:
    return [word.upper() for word in words if len(word) > 5]

# декларативный стиль