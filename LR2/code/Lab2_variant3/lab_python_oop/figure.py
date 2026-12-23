"""Абстрактный базовый класс геометрических фигур."""

from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    """Интерфейс для фигур, умеющих вычислять площадь."""

    @abstractmethod
    def area(self):
        """Вернуть площадь фигуры (действительное число)."""
        raise NotImplementedError
