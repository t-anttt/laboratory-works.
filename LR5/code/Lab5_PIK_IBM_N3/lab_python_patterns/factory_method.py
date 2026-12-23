"""Порождающий паттерн «Фабричный метод»: создание геометрических фигур.

FigureCreator объявляет фабричный метод create(). Каждый наследник
реализует создание своей конкретной фигуры.
"""

from abc import ABC, abstractmethod
from lab_python_oop.figure import Figure
from lab_python_oop.circle import Circle
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.triangle import Triangle


class FigureCreator(ABC):
    """Общий интерфейс для создателей фигур."""

    @abstractmethod
    def create(self, **dimensions: float) -> Figure:
        """Фабричный метод, реализуемый в дочернем классе."""


class CircleCreator(FigureCreator):
    def create(self, **dimensions: float) -> Figure:
        return Circle(dimensions["radius"])


class RectangleCreator(FigureCreator):
    def create(self, **dimensions: float) -> Figure:
        return Rectangle(dimensions["width"], dimensions["height"])


class TriangleCreator(FigureCreator):
    def create(self, **dimensions: float) -> Figure:
        return Triangle(dimensions["a"], dimensions["b"], dimensions["c"])


class ShapeFactory:
    """Выбирает нужный конкретный создатель по названию фигуры."""

    _creators = {
        "круг": CircleCreator,
        "прямоугольник": RectangleCreator,
        "треугольник": TriangleCreator,
        "circle": CircleCreator,
        "rectangle": RectangleCreator,
        "triangle": TriangleCreator,
    }

    @classmethod
    def create(cls, kind: str, **dimensions: float) -> Figure:
        if not isinstance(kind, str):
            raise ValueError("Название фигуры должно быть строкой.")
        creator_class = cls._creators.get(kind.strip().lower())
        if creator_class is None:
            raise ValueError(f"Неизвестный тип фигуры: {kind!r}.")
        try:
            return creator_class().create(**dimensions)
        except KeyError as exc:
            raise ValueError(f"Не указан размер фигуры: {exc.args[0]}.") from exc
