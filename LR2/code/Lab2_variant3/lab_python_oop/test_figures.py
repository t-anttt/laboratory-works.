"""Тесты для лабораторной №2, включая вариант 3."""

import math
import unittest
from .figure import GeometricFigure
from .figure_color import FigureColor
from .rectangle import Rectangle
from .circle import Circle
from .square import Square


class FigureTests(unittest.TestCase):
    def test_variant3_rectangle(self):
        rect = Rectangle(3, 3, "синий")
        self.assertEqual(rect.area(), 9)
        self.assertIn("площадь = 9.00", repr(rect))

    def test_variant3_circle(self):
        circle = Circle(3, "зеленый")
        self.assertAlmostEqual(circle.area(), math.pi * 9)
        self.assertIn("площадь = 28.27", repr(circle))

    def test_variant3_square(self):
        square = Square(3, "красный")
        self.assertEqual(square.area(), 9)
        self.assertEqual(square.side, 3)

    def test_inheritance(self):
        self.assertIsInstance(Square(3, "красный"), Rectangle)
        self.assertIsInstance(Square(3, "красный"), GeometricFigure)

    def test_class_names(self):
        self.assertEqual(Rectangle.get_name(), "Прямоугольник")
        self.assertEqual(Circle.get_name(), "Круг")
        self.assertEqual(Square.get_name(), "Квадрат")

    def test_color_property(self):
        color = FigureColor("синий")
        color.color = "красный"
        self.assertEqual(color.color, "красный")
        with self.assertRaises(ValueError):
            color.color = ""

    def test_invalid_dimensions(self):
        for create in (lambda: Rectangle(0, 3, "синий"),
                       lambda: Circle(-1, "зеленый"),
                       lambda: Square(float("inf"), "красный")):
            with self.subTest(create=create):
                with self.assertRaises(ValueError):
                    create()

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            GeometricFigure()

    def test_general_area(self):
        self.assertEqual(Rectangle(3, 4, "синий").area(), 12)
        self.assertAlmostEqual(Circle(2, "зеленый").area(), 4 * math.pi)


if __name__ == "__main__":
    unittest.main()
