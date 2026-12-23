"""Прямоугольник; наследует Figure.describe без переопределения."""

from .figure import Figure


class Rectangle(Figure):
    def __init__(self, width: float, height: float) -> None:
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    @property
    def width(self) -> float:
        return self.__width

    @width.setter
    def width(self, value: float) -> None:
        self.__width = self.check_positive(value, "Ширина")

    @property
    def height(self) -> float:
        return self.__height

    @height.setter
    def height(self, value: float) -> None:
        self.__height = self.check_positive(value, "Высота")

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

    def scale(self, factor: float) -> None:
        factor = self.check_positive(factor, "Коэффициент масштаба")
        self.width *= factor
        self.height *= factor

    def __str__(self) -> str:
        return f"{super().__str__()} (ширина = {self.width:g}, высота = {self.height:g})"
