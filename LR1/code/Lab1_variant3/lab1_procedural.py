"""Лабораторная работа №1: процедурная парадигма."""

import math
import sys


def read_coefficient(name, argument=None):
    """Считывает конечное действительное число, повторяя ввод при ошибке."""
    value = argument
    while True:
        if value is None:
            value = input(f"Введите коэффициент {name}: ")
        try:
            number = float(value)
            if math.isfinite(number):
                return number
        except ValueError:
            pass
        print(f"Некорректное значение {name}: {value!r}. Повторите ввод.")
        value = None


def solve_equation(a, b, c):
    """Возвращает (дискриминант, корни); None означает бесконечно много корней."""
    discriminant = b * b - 4 * a * c

    if a == 0:
        if b == 0:
            return discriminant, None if c == 0 else []
        possible_y = [-c / b]
    elif discriminant < 0:
        return discriminant, []
    elif discriminant == 0:
        possible_y = [-b / (2 * a)]
    else:
        sqrt_d = math.sqrt(discriminant)
        possible_y = [(-b - sqrt_d) / (2 * a),
                      (-b + sqrt_d) / (2 * a)]

    roots = []
    for y in possible_y:
        if y > 0:
            sqrt_y = math.sqrt(y)
            roots.extend([-sqrt_y, sqrt_y])
        elif y == 0:
            roots.append(0.0)
    return discriminant, sorted(set(roots))


def main():
    arguments = sys.argv[1:4]
    coefficients = []
    for index, name in enumerate(("A", "B", "C")):
        argument = arguments[index] if index < len(arguments) else None
        coefficients.append(read_coefficient(name, argument))

    a, b, c = coefficients
    discriminant, roots = solve_equation(a, b, c)
    print(f"Уравнение: {a:g}*x^4 + {b:g}*x^2 + {c:g} = 0")
    print(f"Дискриминант D = {discriminant:.12g}")
    if roots is None:
        print("Любое действительное число является корнем.")
    elif not roots:
        print("Действительных корней нет.")
    else:
        print("Действительные корни:")
        for number, root in enumerate(roots, start=1):
            print(f"x{number} = {root:.12g}")


if __name__ == "__main__":
    main()
