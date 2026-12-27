def sort_strings(words: list) -> list:
    """Возвращает копию списка, отсортированную по длине и затем по алфавиту."""
    return sorted(words, key=lambda word: (len(word), word))


if __name__ == "__main__":
    words = ["груша", "кот", "банан", "лиса", "дом"]
    print("До сортировки:", words)
    print("После сортировки:", sort_strings(words))
