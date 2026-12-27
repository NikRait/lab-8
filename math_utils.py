def gcd(a: int, b: int) -> int:
    """НОД двух чисел (алгоритм Евклида)."""
    # Пока остаток не равен нулю, заменяем пару (a, b) на (b, a % b).
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """НОК двух чисел."""
    # НОК = |a * b| / НОД(a, b).
    return abs(a * b) // gcd(a, b)


def is_perfect(n: int) -> bool:
    """Проверяет, является ли число совершенным."""
    # Совершенное число должно быть больше 1.
    if n < 2:
        return False
    # Суммируем все собственные делители числа n.
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    # Число совершенно, если сумма делителей равна самому числу.
    return divisors_sum == n
