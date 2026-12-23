import math

def pyramid_volume(s1, s2, h):
    return (1 / 3) * h * (s1 + math.sqrt(s1 * s2) + s2)# Функция для расчета объема усеченной пирамиды

def start_pyramid():
    s1 = float(input("Введите площадь нижнего основания: "))
    s2 = float(input("Введите площадь верхнего основания: "))
    h = float(input("Введите высоту: "))

    result = pyramid_volume(s1, s2, h)
    print("Объем усеченной пирамиды:", round(result, 2))

if __name__ == "__main__":
    start_pyramid()