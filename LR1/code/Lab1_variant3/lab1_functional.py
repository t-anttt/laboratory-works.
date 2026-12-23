"""Лабораторная работа №1: функциональный подход и match/case (Python 3.10+)."""

import math
import sys


def read_coefficient(name, argument=None):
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


def roots_from_y(y):
    """Чистая функция, восстанавливающая x по значению y = x**2."""
    match y:
        case _ if y < 0:
            return ()
        case 0:
            return (0.0,)
        case _:
            value = math.sqrt(y)
            return (-value, value)


def solve_equation(a, b, c):
    """Чистая функция; варианты определяются сопоставлением с образцом."""
    discriminant = b * b - 4 * a * c

    match (a, b, c):
        case (0, 0, 0):
            return discriminant, None
        case (0, 0, _):
            return discriminant, ()
        case (0, _, _):
            possible_y = (-c / b,)
        case _ if discriminant < 0:
            return discriminant, ()
        case _ if discriminant == 0:
            possible_y = (-b / (2 * a),)
        case _:
            sqrt_d = math.sqrt(discriminant)
            possible_y = ((-b - sqrt_d) / (2 * a),
                          (-b + sqrt_d) / (2 * a))

    roots = tuple(sorted(set(root
                             for y in possible_y
                             for root in roots_from_y(y))))
    return discriminant, roots


def main():
    arguments = sys.argv[1:4]
    values = tuple(read_coefficient(name,
                                    arguments[i] if i < len(arguments) else None)
                   for i, name in enumerate(("A", "B", "C")))
    discriminant, roots = solve_equation(*values)
    a, b, c = values
    print(f"Уравнение: {a:g}*x^4 + {b:g}*x^2 + {c:g} = 0")
    print(f"Дискриминант D = {discriminant:.12g}")
    match roots:
        case None:
            print("Любое действительное число является корнем.")
        case ():
            print("Действительных корней нет.")
        case _:
            print("Действительные корни:")
            for number, root in enumerate(roots, start=1):
                print(f"x{number} = {root:.12g}")


if __name__ == "__main__":
    main()
