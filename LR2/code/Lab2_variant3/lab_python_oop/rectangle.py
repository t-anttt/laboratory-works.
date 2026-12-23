"""Прямоугольник как подкласс абстрактной геометрической фигуры."""

from math import isfinite

from .figure import GeometricFigure
from .figure_color import FigureColor


class Rectangle(GeometricFigure):
    NAME = "Прямоугольник"

    def __init__(self, width, height, color):
        for title, value in (("Ширина", width), ("Высота", height)):
            if (not isinstance(value, (int, float)) or isinstance(value, bool)
                    or not isfinite(value) or value <= 0):
                raise ValueError("{} должна быть положительным числом".format(title))
        self.width = width
        self.height = height
        self.color = FigureColor(color)

    @classmethod
    def get_name(cls):
        """Возвращает название фигуры из поля данных класса."""
        return cls.NAME

    def area(self):
        return self.width * self.height

    def __repr__(self):
        return "{}: ширина = {:g}, высота = {:g}, цвет = {}, площадь = {:.2f}".format(
            self.get_name(), self.width, self.height, self.color.color, self.area()
        )
