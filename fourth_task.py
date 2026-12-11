def sum_digits(n: int) -> int:
    """Сумма цифр числа."""
    # Базовый случай: число состоит из одной цифры.
    if n < 10:
        return n
    # Берём последнюю цифру и рекурсивно обрабатываем оставшуюся часть.
    return n % 10 + sum_digits(n // 10)


def reverse_string(s: str) -> str:
    """Переворот строки."""
    # Строка из нуля или одного символа уже перевёрнута.
    if len(s) <= 1:
        return s
    # Первый символ переносим в конец перевёрнутой оставшейся строки.
    return reverse_string(s[1:]) + s[0]


def is_palindrome(s: str) -> bool:
    """Проверка палиндрома."""
    # Строка из нуля или одного символа является палиндромом.
    if len(s) <= 1:
        return True
    # Если крайние символы различаются, строка не палиндром.
    if s[0] != s[-1]:
        return False
    # Иначе проверяем строку без крайних символов.
    return is_palindrome(s[1:-1])


def binary_search(arr, target, low=0, high=None):
    """Бинарный поиск."""
    # При первом вызове high задаёт последний индекс массива.
    if high is None:
        high = len(arr) - 1
    # Границы пересеклись — элемента в массиве нет.
    if low > high:
        return -1
    # Находим середину текущего диапазона.
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        # Цель правее середины — ищем в правой половине.
        return binary_search(arr, target, mid + 1, high)
    else:
        # Цель левее середины — ищем в левой половине.
        return binary_search(arr, target, low, mid - 1)


# Тесты
print(sum_digits(12345))                  # 15
print(reverse_string("Python"))           # nohtyP
print(is_palindrome("racecar"))           # True
print(binary_search([1, 2, 3, 4, 5], 3))  # 2
