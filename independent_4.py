def fibonacci(number: int, cache=None) -> int:
    """Считает число Фибоначчи и сохраняет результаты в словаре."""
    if not isinstance(number, int) or number < 0:
        raise ValueError("Номер числа Фибоначчи должен быть целым и неотрицательным.")
    if number < 2:
        return number
    if cache is None:
        cache = {}
    if number not in cache:
        cache[number] = fibonacci(number - 1, cache) + fibonacci(number - 2, cache)
    return cache[number]


if __name__ == "__main__":
    saved = {}
    print("Первые 10 чисел Фибоначчи:", [fibonacci(n, saved) for n in range(10)])
