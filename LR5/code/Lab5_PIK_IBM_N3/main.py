"""Лабораторная №5. Паттерны + тестирование. Вариант 3."""

import argparse
from tabulate import tabulate  # Внешняя библиотека, установленная через pip.

from lab_python_patterns import (
    ShapeFactory, LabeledFigure, ShapeCalculator, AreaStrategy, PerimeterStrategy
)


def demonstrate(n: int = 3) -> None:
    """Демонстрация паттернов на предметной области лабораторной №2."""
    if n <= 0:
        raise ValueError("Номер варианта должен быть положительным.")

    # 1. Фабричный метод: создание через общий интерфейс.
    figures = [
        ShapeFactory.create("круг", radius=n),
        ShapeFactory.create("прямоугольник", width=n, height=n + 1),
        ShapeFactory.create("треугольник", a=n, b=n + 1, c=n + 2),
    ]

    # 2. Стратегия: выбор характеристики без изменения класса фигуры.
    calculator = ShapeCalculator(AreaStrategy())
    rows = []
    for figure in figures:
        area = calculator.calculate(figure)
        calculator.strategy = PerimeterStrategy()
        perimeter = calculator.calculate(figure)
        calculator.strategy = AreaStrategy()
        rows.append([figure.name, f"{area:.2f}", f"{perimeter:.2f}"])

    print(f"=== Лабораторная №5. Вариант {n} ===")
    print("Паттерн Фабричный метод: созданы три фигуры.")
    print("Паттерн Стратегия: вычислены площадь и периметр.")
    print("Внешний пакет tabulate оформляет результаты в таблицу:")
    print(tabulate(rows, headers=["Фигура", "Площадь", "Периметр"], tablefmt="grid", disable_numparse=True))

    # 3. Декоратор: добавление маркировки без изменения исходной фигуры.
    marked = LabeledFigure(figures[0], "Вариант 3")
    print("\nПаттерн Декоратор: добавляем метку, вычисления сохраняются.")
    print(marked)
    print(f"Площадь декорированного круга: {marked.area():.2f}")


def read_positive(label: str) -> float:
    while True:
        try:
            value = float(input(f"{label}: ").replace(",", "."))
            if value > 0:
                return value
            print("Нужно положительное число.")
        except ValueError:
            print("Введите корректное число.")


def interactive() -> None:
    """Выбор фигуры пользователем, как в лабораторной №2."""
    print("Выбор фигуры: 1 — круг, 2 — прямоугольник, 3 — треугольник")
    print("0 — выход")
    while True:
        try:
            choice = input("Номер фигуры: ").strip()
        except EOFError:
            return
        if choice == "0":
            return
        try:
            if choice == "1":
                figure = ShapeFactory.create("круг", radius=read_positive("Радиус"))
            elif choice == "2":
                figure = ShapeFactory.create("прямоугольник",
                    width=read_positive("Ширина"), height=read_positive("Высота"))
            elif choice == "3":
                figure = ShapeFactory.create("треугольник",
                    a=read_positive("Сторона a"), b=read_positive("Сторона b"),
                    c=read_positive("Сторона c"))
            else:
                print("Выберите 0, 1, 2 или 3.")
                continue
            marked = LabeledFigure(figure, "Пользовательская фигура")
            calculator = ShapeCalculator(AreaStrategy())
            print(marked)
            print(f"Площадь: {calculator.calculate(marked):.2f}")
            calculator.strategy = PerimeterStrategy()
            print(f"Периметр: {calculator.calculate(marked):.2f}")
        except (ValueError, OverflowError) as exc:
            print("Ошибка:", exc)


def main() -> None:
    parser = argparse.ArgumentParser(description="ЛР №5: три паттерна, вариант 3")
    parser.add_argument("variant", nargs="?", type=int, default=3,
                        help="Номер варианта для демонстрации (по умолчанию 3)")
    parser.add_argument("--interactive", action="store_true", help="Выбор фигуры вручную")
    args = parser.parse_args()
    if args.interactive:
        interactive()
    else:
        demonstrate(args.variant)


if __name__ == "__main__":
    main()
