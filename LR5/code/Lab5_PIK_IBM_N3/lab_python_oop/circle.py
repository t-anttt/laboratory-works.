"""Круг: площадь, длина окружности, свойства и переопределение метода."""

from math import pi
from typing import overload
from .figure import Figure


class Circle(Figure):
    def __init__(self, radius: float) -> None:
        super().__init__("Круг")
        self.radius = radius

    @property
    def radius(self) -> float:
        return self.__radius

    @radius.setter
    def radius(self, value: float) -> None:
        self.__radius = self.check_positive(value, "Радиус")

    @property
    def diameter(self) -> float:
        """Вычисляемое свойство (диаметр = 2 × радиус)."""
        return 2 * self.radius

    def area(self) -> float:
        return pi * self.radius ** 2

    def perimeter(self) -> float:
        """Для круга периметр — это длина окружности."""
        return 2 * pi * self.radius

    def scale(self, factor: float) -> None:
        self.radius *= self.check_positive(factor, "Коэффициент масштаба")

    # Две допустимые формы вызова одного метода. В Python это типизированная
    # имитация перегрузки: работает одна реализация с необязательным аргументом.
    @overload
    def describe(self, precision: int = 2) -> str: ...

    @overload
    def describe(self, precision: int, *, include_diameter: bool) -> str: ...

    def describe(self, precision: int = 2, *, include_diameter: bool = False) -> str:
        """Переопределение метода Figure.describe с расширенной сигнатурой."""
        result = super().describe(precision)
        if include_diameter:
            result += f", диаметр = {self.diameter:.{precision}f}"
        return result

    def __str__(self) -> str:
        return f"{super().__str__()} (радиус = {self.radius:g})"
