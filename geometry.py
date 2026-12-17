from math import pi, sin, radians


def area_of_circle(radius: float):
    '''Вычисляет площадь окружности через радиус.
        radius - float value
    '''
    return pi * radius**2


def parallel_area_height(height: float, side: float):
    return height * side


def parallel_area_angle(fside: float, sside: float, angle: float):
    return fside * sside * sin(radians(angle))


def trian_area_height(h: float, tri_side: float):
    '''Calculates area of triangle through its height.
        h - float value,
        tri_side - float value of side on which height is places
    '''
    return 0.5 * parallel_area_height(h, tri_side)


def trian_area_sides(first_side: float, second_side: float, angle: float):
    '''Calculates area of triangle through sinus.
        first_side - float value of side,
        second_side - float value of side,
        angle - float value of angle between sides in degrees
    '''
    return 0.5 * parallel_area_angle(first_side, second_side, angle)


def rect_area_sides(fside: float, sside: float):
    '''Calculates area of rectangle through its sides.
        h - float value,
        tri_side - float value of side on which height is places
    '''
    return parallel_area_height(fside, sside)


def rect_area_angle(fside: float, sside: float, angle: float):
    '''Calculates are of rectangle through sinus.
        fside - float value of side,
        sside - float value of side,
        angle - float value of angle between sides in degrees
    '''
    return parallel_area_angle(fside, sside, angle)
