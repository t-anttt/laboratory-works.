"""Поведенческий паттерн «Стратегия»: смена вычисляемой характеристики."""

from abc import ABC, abstractmethod
from lab_python_oop.figure import Figure


class MeasurementStrategy(ABC):
    """Интерфейс алгоритма вычисления характеристики фигуры."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Название вычисляемой характеристики."""

    @abstractmethod
    def calculate(self, figure: Figure) -> float:
        """Вычисление выбранной характеристики."""


class AreaStrategy(MeasurementStrategy):
    @property
    def name(self) -> str:
        return "Площадь"

    def calculate(self, figure: Figure) -> float:
        return figure.area()


class PerimeterStrategy(MeasurementStrategy):
    @property
    def name(self) -> str:
        return "Периметр"

    def calculate(self, figure: Figure) -> float:
        return figure.perimeter()


class ShapeCalculator:
    """Контекст: пользователь может заменить стратегию во время работы."""

    def __init__(self, strategy: MeasurementStrategy) -> None:
        self.strategy = strategy

    @property
    def strategy(self) -> MeasurementStrategy:
        return self._strategy

    @strategy.setter
    def strategy(self, value: MeasurementStrategy) -> None:
        if not isinstance(value, MeasurementStrategy):
            raise TypeError("Ожидается объект MeasurementStrategy.")
        self._strategy = value

    def calculate(self, figure: Figure) -> float:
        return self.strategy.calculate(figure)
