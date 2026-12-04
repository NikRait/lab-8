def factorial(n: int) -> int:
    """Вычисляет факториал числа n рекурсивно."""
    # Базовый случай: 0! = 1! = 1.
    if n <= 1:
        return 1
    # Рекурсивный шаг: n! = n * (n - 1)!.
    return n * factorial(n - 1)


def factorial_iter(n: int) -> int:
    """Итеративная версия."""
    result = 1
    # Последовательно умножаем результат на 1, 2, ..., n.
    for i in range(1, n + 1):
        result *= i
    return result


# Проверяем, что обе версии дают одинаковый результат.
print(factorial(5))       # 120
print(factorial_iter(5))  # 120
