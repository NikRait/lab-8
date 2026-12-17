import os
import traceback
from datetime import datetime

# ==========================================
# НАСТРОЙКА ЛОГИРОВАНИЯ
# ==========================================

os.makedirs("logs", exist_ok=True)

LOG_FILE = "logs/app.txt"


def _write_log(level, message):
    """Записывает событие в текстовый файл."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{timestamp} | {level} | {message}\n")


def _log_info(message):
    """Записывает обычное событие."""
    _write_log("INFO", message)


def _log_warning(message):
    """Записывает предупреждение."""
    _write_log("WARNING", message)


def _log_error(message):
    """Записывает ошибку."""
    _write_log("ERROR", message)


def _log_exception(error):
    """Записывает исключение вместе с traceback."""

    _write_log(
        "ERROR",
        f"{type(error).__name__}: {error}"
    )

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        traceback.print_exception(
            type(error),
            error,
            error.__traceback__,
            file=file
        )

        file.write("\n")

# ==========================================
# Безопасный ввод
# ==========================================

def safe_int(promt, min_value=None, max_value=None, default=None):
    """Безопасно читате целые числа и возвращает ошибки если они есть
    min_value - нижняя граница
    max_value - веръняя граница
    default - значение по умолчанию

    """
    while True:
        try:
            raw = input(promt).strip() # Убираем пробелы

            if raw == "" and default is not None: # если значение по умолчанию указано, вернуть его в случае пустоты.
                _log_info(f"safe_int: пустой ввод, использовано default={default}")
                return default
            value = int(raw)

            if min_value is not None and value < min_value:
                _log_warning(f"safe_int: {value} меньше {min_value}")
                print(f"Ошибка: значение меньше {min_value}")
                #запись в лог
                continue
            if max_value is not None and value > max_value:
                _log_warning(f"safe_int: {value} больше {max_value}")
                print(f"Ошибка: значение больше {max_value}")
                #запись в лог
                continue
            _log_info(f"safe_int: успешный ввод {value}")
            #Запись в лог
            return value
        except ValueError as e:
            _log_warning(f"safe_int: некорректный ввод {raw!r}")
            print("Ошибка: введите целое число")
        except (KeyboardInterrupt, EOFError) as e:
            _log_exception(e) #Если пользователь сам завершил работу
            #запись в лог
            raise

def safe_float(prompt, min_value=None, max_value=None, default=None):
    """Безопасно читает дробное число (например, 3.5 или 3,5).

    min_value - нижняя граница
    max_value - веръняя граница
    default - значение по умолчанию"""
    while True:
        try:
            raw = input(prompt).strip() # Убираем пробелы

            if raw == "" and default is not None: # если значение по умолчанию указано, вернуть его в случае пустоты.
                #запись в лог
                _log_info(f"safe_float: пустой ввод, использовано default={default}")
                return default

            # поддержка запятой: 3,5 -> 3.5
            value = float(raw.replace(",", "."))

            if min_value is not None and value < min_value:
                #запись в лог
                _log_warning(f"safe_float: {value} меньше {min_value}")
                print(f"Ошибка: значение меньше {min_value}")
                continue

            if max_value is not None and value > max_value:
                #запись в лог
                _log_warning(f"safe_float: {value} больше {max_value}")
                print(f"Ошибка: значение больше {max_value}")
                continue

            _log_info(f"safe_float: успешный ввод {value}")
            #запись в лог
            return value

        except ValueError as e:
            _log_warning(f"safe_float: некорректный ввод {raw!r}")
            print("Ошибка: введите число (например, 3.5).")
        except (KeyboardInterrupt, EOFError) as e: #Если пользователь сам завершил работу
            #запись в лог
            _log_exception(e)
            raise

def safe_str(prompt, min_len=1, max_len=None, allow_empty=False, default=None):
    """Безопасный ввод строки. Настройка минимальной и максимальной длины. Значение по умолчанию"""
    while True:
        try:
            raw = input(prompt).strip() # Убираем пробелы

            if raw == "" and default is not None: # если значение по умолчанию указано, вернуть его в случае пустоты.
                #запись в лог
                _log_info(f"safe_str: пустой ввод, использовано default={default!r}")
                return default

            if not raw and not allow_empty:
                #запись в лог
                _log_warning("safe_str: пустая строка запрещена")
                print("Ошибка: строка не может быть пустой")
                continue

            if len(raw) < min_len:
                #запись в лог
                _log_warning(f"safe_str: длина {len(raw)} меньше {min_len}")
                print(f"Ошибка: минимальная длина — {min_len}")
                continue

            if max_len is not None and len(raw) > max_len:
                #запись в лог
                _log_warning(f"safe_str: длина {len(raw)} больше {max_len}")
                print(f"Ошибка: максимальная длина — {max_len}")
                continue

            #запись в лог
            _log_info(f"safe_str: успешный ввод {raw!r}")
            return raw

        except (KeyboardInterrupt, EOFError) as e: #Если пользователь сам завершил работу
            #запись в лог
            _log_exception(e)
            raise
