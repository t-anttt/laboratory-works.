"""Базовый абстрактный класс для плоских геометрических фигур."""

from abc import ABC, abstractmethod
import math


class Figure(ABC):
    """Общий интерфейс для круга, прямоугольника и треугольника."""

    def __init__(self, name: str) -> None:
        self.name = name

    @property
    def name(self) -> str:
        """Название фигуры (доступ для чтения)."""
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название фигуры не может быть пустым.")
        self.__name = value.strip()

    @staticmethod
    def check_positive(value: float, label: str) -> float:
        """Общая проверка положительного конечного размера."""
        if isinstance(value, bool):
            raise ValueError(f"{label}: требуется положительное число.")
        try:
            number = float(value)
        except (ValueError, TypeError) as error:
            raise ValueError(f"{label}: требуется число.") from error
        if not math.isfinite(number) or number <= 0:
            raise ValueError(f"{label}: требуется положительное конечное число.")
        return number

    @abstractmethod
    def area(self) -> float:
        """Вычислить площадь."""

    @abstractmethod
    def perimeter(self) -> float:
        """Вычислить периметр."""

    @abstractmethod
    def scale(self, factor: float) -> None:
        """Изменить размеры фигуры в указанное число раз."""

    def describe(self, precision: int = 2) -> str:
        """Общий метод описания (унаследован Rectangle и Triangle)."""
        return (f"{self.name}: площадь = {self.area():.{precision}f}, "
                f"периметр = {self.perimeter():.{precision}f}")

    def __str__(self) -> str:
        """Человекочитаемое представление объекта для print(figure)."""
        return self.describe()
