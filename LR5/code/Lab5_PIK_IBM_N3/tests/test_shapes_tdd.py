"""TDD-проверки с pytest: обычные тесты, параметризация и исключения.

Сценарий TDD: сначала формулируем ожидание (тест), затем пишем код,
после прохождения тестов улучшаем реализацию без изменения поведения.
"""

import math
import pytest
from lab_python_oop import Circle, Rectangle, Triangle
from lab_python_patterns import (
    ShapeFactory, FigureCreator, CircleCreator, RectangleCreator, TriangleCreator,
    LabeledFigure, ShapeCalculator, AreaStrategy, PerimeterStrategy
)


@pytest.mark.parametrize("kind,params,expected_type,area,perimeter", [
    ("круг", {"radius": 3}, Circle, 9 * math.pi, 6 * math.pi),
    ("прямоугольник", {"width": 3, "height": 4}, Rectangle, 12, 14),
    ("треугольник", {"a": 3, "b": 4, "c": 5}, Triangle, 6, 12),
])
def test_factory_creates_figures(kind, params, expected_type, area, perimeter):
    figure = ShapeFactory.create(kind, **params)
    assert isinstance(figure, expected_type)
    assert figure.area() == pytest.approx(area)
    assert figure.perimeter() == pytest.approx(perimeter)


@pytest.mark.parametrize("creator,params,expected_type", [
    (CircleCreator, {"radius": 3}, Circle),
    (RectangleCreator, {"width": 3, "height": 4}, Rectangle),
    (TriangleCreator, {"a": 3, "b": 4, "c": 5}, Triangle),
])
def test_factory_method_subclasses(creator, params, expected_type):
    assert issubclass(creator, FigureCreator)
    assert isinstance(creator().create(**params), expected_type)


def test_factory_accepts_english_names_and_case():
    assert isinstance(ShapeFactory.create(" CIRCLE ", radius=2), Circle)


@pytest.mark.parametrize("kind,params", [
    ("круг", {"radius": -1}),
    ("прямоугольник", {"width": 0, "height": 3}),
    ("треугольник", {"a": 1, "b": 2, "c": 3}),
])
def test_invalid_dimensions_rejected(kind, params):
    with pytest.raises(ValueError):
        ShapeFactory.create(kind, **params)


def test_missing_dimension_reports_error():
    with pytest.raises(ValueError, match="Не указан размер"):
        ShapeFactory.create("круг")


def test_unknown_kind_reports_error():
    with pytest.raises(ValueError, match="Неизвестный тип"):
        ShapeFactory.create("пятиугольник", side=3)


def test_factory_name_must_be_text():
    with pytest.raises(ValueError):
        ShapeFactory.create(None)


def test_decorator_adds_label_but_not_changes_geometry():
    circle = Circle(3)
    decorated = LabeledFigure(circle, "Эксперимент")
    assert "Эксперимент" in str(decorated)
    assert decorated.area() == pytest.approx(circle.area())
    assert decorated.perimeter() == pytest.approx(circle.perimeter())


def test_decorator_delegates_scaling():
    rectangle = Rectangle(3, 4)
    wrapped = LabeledFigure(rectangle, "Размеры")
    wrapped.scale(2)
    assert rectangle.area() == pytest.approx(48)
    assert wrapped.perimeter() == pytest.approx(28)


def test_empty_label_rejected():
    with pytest.raises(ValueError):
        LabeledFigure(Circle(3), "   ")


def test_non_figure_rejected():
    with pytest.raises(TypeError):
        LabeledFigure("не фигура", "Метка")


def test_strategy_changes_at_runtime():
    figure = Rectangle(3, 4)
    calculator = ShapeCalculator(AreaStrategy())
    assert calculator.strategy.name == "Площадь"
    assert calculator.calculate(figure) == pytest.approx(12)
    calculator.strategy = PerimeterStrategy()
    assert calculator.strategy.name == "Периметр"
    assert calculator.calculate(figure) == pytest.approx(14)


def test_strategy_on_triangle_and_circle():
    calc = ShapeCalculator(PerimeterStrategy())
    assert calc.calculate(Triangle(3, 4, 5)) == pytest.approx(12)
    assert calc.calculate(Circle(3)) == pytest.approx(6 * math.pi)


def test_reject_invalid_strategy():
    with pytest.raises(TypeError):
        ShapeCalculator("площадь")


def test_new_strategy_can_be_set():
    calc = ShapeCalculator(AreaStrategy())
    with pytest.raises(TypeError):
        calc.strategy = 12


def test_figure_name_and_original_lab2_interface_preserved():
    circle = ShapeFactory.create("круг", radius=3)
    assert circle.name == "Круг"
    assert circle.diameter == pytest.approx(6)
    assert "диаметр" in circle.describe(2, include_diameter=True)
