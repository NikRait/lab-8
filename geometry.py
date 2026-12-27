from math import pi, radians, sin

from geometry_validation import validate_lengths


def area_of_circle(radius: float, precision: int = 15) -> float:
    """Считает площадь круга, округляя число π до precision знаков."""
    validate_lengths(radius)
    if not isinstance(precision, int) or precision < 0:
        raise ValueError("Точность π должна быть неотрицательным целым числом.")
    return round(pi, precision) * radius**2


def parallel_area_height(height: float, side: float) -> float:
    """Считает площадь параллелограмма по высоте и основанию."""
    validate_lengths(height, side)
    return height * side


def parallel_area_angle(fside: float, sside: float, angle: float) -> float:
    """Считает площадь параллелограмма по двум сторонам и углу в градусах."""
    validate_lengths(fside, sside)
    if not 0 <= angle <= 180:
        raise ValueError("Угол должен быть от 0 до 180 градусов.")
    return fside * sside * sin(radians(angle))


def trian_area_height(h: float, tri_side: float) -> float:
    """Считает площадь треугольника по высоте и основанию."""
    return 0.5 * parallel_area_height(h, tri_side)


def trian_area_sides(first_side: float, second_side: float, angle: float) -> float:
    """Считает площадь треугольника по двум сторонам и углу между ними."""
    return 0.5 * parallel_area_angle(first_side, second_side, angle)


def rect_area_sides(fside: float, sside: float) -> float:
    """Считает площадь прямоугольника по двум сторонам."""
    return parallel_area_height(fside, sside)


def rect_area_angle(fside: float, sside: float, angle: float) -> float:
    """Считает площадь через стороны и угол: для прямоугольника угол равен 90°."""
    return parallel_area_angle(fside, sside, angle)
