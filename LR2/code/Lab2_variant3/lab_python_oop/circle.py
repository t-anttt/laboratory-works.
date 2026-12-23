"""Круг как подкласс абстрактной геометрической фигуры."""

import math

from .figure import GeometricFigure
from .figure_color import FigureColor


class Circle(GeometricFigure):
    NAME = "Круг"

    def __init__(self, radius, color):
        if (not isinstance(radius, (int, float)) or isinstance(radius, bool)
                or not math.isfinite(radius) or radius <= 0):
            raise ValueError("Радиус должен быть положительным числом")
        self.radius = radius
        self.color = FigureColor(color)

    @classmethod
    def get_name(cls):
        return cls.NAME

    def area(self):
        return math.pi * self.radius ** 2

    def __repr__(self):
        return "{}: радиус = {:g}, цвет = {}, площадь = {:.2f}".format(
            self.get_name(), self.radius, self.color.color, self.area()
        )
