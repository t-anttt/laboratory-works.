"""Квадрат как частный случай прямоугольника."""

from .rectangle import Rectangle


class Square(Rectangle):
    NAME = "Квадрат"

    def __init__(self, side, color):
        self.side = side
        super().__init__(side, side, color)

    def __repr__(self):
        return "{}: сторона = {:g}, цвет = {}, площадь = {:.2f}".format(
            self.get_name(), self.side, self.color.color, self.area()
        )
