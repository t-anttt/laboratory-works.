"""Структурный паттерн «Декоратор»: маркировка фигур без изменения их классов."""

from lab_python_oop.figure import Figure


class FigureDecorator(Figure):
    """Обёртка сохраняет интерфейс Figure и делегирует работу фигуре."""

    def __init__(self, figure: Figure) -> None:
        if not isinstance(figure, Figure):
            raise TypeError("Декоратору нужна геометрическая фигура.")
        super().__init__(figure.name)
        self._figure = figure

    def area(self) -> float:
        return self._figure.area()

    def perimeter(self) -> float:
        return self._figure.perimeter()

    def scale(self, factor: float) -> None:
        self._figure.scale(factor)

    def describe(self, precision: int = 2) -> str:
        return self._figure.describe(precision)


class LabeledFigure(FigureDecorator):
    """Добавляет к описанию произвольную метку, сохраняя площадь и периметр."""

    def __init__(self, figure: Figure, label: str) -> None:
        super().__init__(figure)
        if not isinstance(label, str) or not label.strip():
            raise ValueError("Метка фигуры не может быть пустой.")
        self._label = label.strip()

    @property
    def label(self) -> str:
        return self._label

    def describe(self, precision: int = 2) -> str:
        return f"[{self.label}] {self._figure.describe(precision)}"

    def __str__(self) -> str:
        return self.describe()
