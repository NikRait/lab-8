# Лабораторная работа 8. Функции и модули

Python-часть лабораторной: пользовательские функции, рекурсия и собственные
модули. Сторонние библиотеки не используются, достаточно Python 3.8+.

## Файлы

| Файл | Описание |
|------|----------|
| `first_task.py` | `is_prime(n)` — проверка числа на простоту (перебор делителей до √n). Выводит простые числа от 1 до 19. |
| `second_task.py` | `factorial(n)` — рекурсивный факториал и `factorial_iter(n)` — итеративный; выводит 5! обоими способами. |
| `third_task.py` | Демонстрирует модуль `math_utils.py`: НОД(48, 18), НОК(4, 6), проверка совершенного числа 28. |
| `fourth_task.py` | Рекурсивные алгоритмы: сумма цифр числа, переворот строки, проверка палиндрома, бинарный поиск. |
| `main.py` | Демонстрирует модули `geometry.py` и `power.py`: 2¹⁰ и площади фигур. |
| `math_utils.py` | Модуль: `gcd(a, b)`, `lcm(a, b)`, `is_perfect(n)`. |
| `geometry.py` | Модуль: площади круга, треугольника, параллелограмма и прямоугольника (через стороны, высоту или угол). |
| `power.py` | Модуль: рекурсивная функция `power(base, exp)`. |
| `safe_input.py` | Модуль безопасного ввода: `safe_int`, `safe_float`, `safe_str` с проверкой границ и логированием в `logs/app.txt`. Сейчас ни один скрипт его не импортирует — модуль можно подключать в своих программах. |

## Запуск

Из директории `LABA_8`:

```bash
python3 first_task.py
python3 second_task.py
python3 third_task.py
python3 fourth_task.py
python3 main.py
```

Пример ожидаемого вывода:

```text
first_task.py  -> 2 3 5 7 11 13 17 19
second_task.py -> 120
                  120
third_task.py  -> 6
                  12
                  True
fourth_task.py -> 15
                  nohtyP
                  True
                  2
main.py        -> 2^10: 1024
                  Area of trinagle: 14.0, ...
```

## Использование модулей в своём коде

```python
from math_utils import gcd, lcm, is_perfect
from geometry import area_of_circle, trian_area_sides
from power import power
from safe_input import safe_int

print(gcd(48, 18))              # 6
print(area_of_circle(10))       # 314.159...
print(power(2, 10))             # 1024
age = safe_int("Возраст: ", min_value=0, max_value=120)
```

При вызове функций из `safe_input.py` автоматически создаётся директория
`logs/` и файл `logs/app.txt`, куда записываются успешные вводы, предупреждения
и ошибки.
