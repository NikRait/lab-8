from math import sin
from power import power
from geometry import trian_area_height, trian_area_sides, rect_area_angle, rect_area_sides, area_of_circle


print(f"2^10: {power(2, 10)}")

print(f"Area of trinagle: {trian_area_height(4, 7)}, Sides area triangle: {trian_area_sides(10, 11, 45)},\
    Rectangel area: {rect_area_sides(10, 20)}, rectanle through angle: {rect_area_angle(10, 20, 90)}, circle area: {area_of_circle(10)}")
