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
| `main.py` | Меню для расчёта площадей и возведения в степень. |
| `math_utils.py` | Модуль: `gcd(a, b)`, `lcm(a, b)`, `is_perfect(n)`. |
| `geometry.py` | Площади фигур; для круга можно указать число знаков после запятой у π. |
| `power.py` | Рекурсивное и итеративное возведение в степень; при запуске сравнивает их с `**`. |
| `independent_4.py` | Рекурсивная функция Фибоначчи с кэшем в словаре. |
| `independent_5.py` | Сортировка строк по длине и алфавиту с помощью `lambda`. |
| `geometry_validation.py` | Проверяет размеры фигур. `main.py` обрабатывает ошибки геометрического модуля. |
| `safe_input.py` | Модуль безопасного ввода: `safe_int`, `safe_float`, `safe_str` с проверкой границ и логированием в `logs/app.txt`. Сейчас ни один скрипт его не импортирует — модуль можно подключать в своих программах. |

## Запуск

Из директории `LABA_8`:

```bash
python3 first_task.py
python3 second_task.py
python3 third_task.py
python3 fourth_task.py
python3 main.py
python3 power.py
python3 independent_4.py
python3 independent_5.py
```

В меню `main.py` выбери фигуру или возведение в степень. Пункт `0` завершает программу.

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
