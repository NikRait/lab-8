"""Меню самостоятельной работы: геометрия и степень."""

from geometry import area_of_circle, rect_area_sides, trian_area_height
from power import power


def main() -> None:
    """Запускает меню и обрабатывает ошибки ввода."""
    while True:
        print("\n1. Круг  2. Прямоугольник  3. Треугольник  4. Степень  0. Выход")
        try:
            choice = input("Пункт: ").strip()
            if choice == "0":
                return
            if choice == "1":
                radius = float(input("Радиус: "))
                precision = input("Знаков для π (Enter — 15): ").strip()
                if precision:
                    area = area_of_circle(radius, int(precision))
                else:
                    area = area_of_circle(radius)
                print(f"Площадь круга: {area}")
            elif choice == "2":
                width = float(input("Ширина: "))
                height = float(input("Высота: "))
                print(f"Площадь прямоугольника: {rect_area_sides(width, height)}")
            elif choice == "3":
                side = float(input("Основание: "))
                height = float(input("Высота: "))
                print(f"Площадь треугольника: {trian_area_height(height, side)}")
            elif choice == "4":
                base = float(input("Основание степени: "))
                exp = int(input("Показатель: "))
                print(f"Результат: {power(base, exp)}")
            else:
                print("Нет такого пункта.")
        except EOFError:
            return
        except (ValueError, ArithmeticError) as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
