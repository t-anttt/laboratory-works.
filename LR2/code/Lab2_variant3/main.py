"""ЛР №2, вариант (номер в списке) 3. ООП и геометрические фигуры."""

import argparse

from tabulate import tabulate  # Внешний пакет: pip install tabulate.

from lab_python_oop.circle import Circle
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square


def create_figures(n):
    """Создать фигуры, заданные условиями лабораторной."""
    if n <= 0:
        raise ValueError("N должен быть положительным числом")
    return [Rectangle(n, n, "синий"), Circle(n, "зеленый"), Square(n, "красный")]


def main():
    parser = argparse.ArgumentParser(description="ЛР №2: ООП на Python, вариант №3")
    parser.add_argument("N", nargs="?", type=int, default=3,
                        help="номер по списку группы (по умолчанию 3)")
    args = parser.parse_args()
    if args.N <= 0:
        parser.error("N должен быть положительным целым числом")

    figures = create_figures(args.N)
    print("Лабораторная №2. Объектно-ориентированные возможности Python")
    print("Вариант (N): {}".format(args.N))
    print("\nОбъекты геометрических фигур:")
    for figure in figures:
        print(repr(figure))

    # Вызов функции внешнего пакета tabulate, установленного через pip.
    rows = [[fig.get_name(), fig.color.color, "{:.2f}".format(fig.area())]
            for fig in figures]
    print("\nТаблица из внешнего пакета tabulate:")
    print(tabulate(rows, headers=["Фигура", "Цвет", "Площадь"], tablefmt="grid"))


if __name__ == "__main__":
    main()
