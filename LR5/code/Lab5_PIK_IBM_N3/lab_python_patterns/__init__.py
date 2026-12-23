"""Лабораторная работа №5: три шаблона проектирования."""

from .factory_method import ShapeFactory, FigureCreator, CircleCreator, RectangleCreator, TriangleCreator
from .decorator import FigureDecorator, LabeledFigure
from .strategy import MeasurementStrategy, AreaStrategy, PerimeterStrategy, ShapeCalculator

__all__ = [
    'ShapeFactory', 'FigureCreator', 'CircleCreator', 'RectangleCreator', 'TriangleCreator',
    'FigureDecorator', 'LabeledFigure',
    'MeasurementStrategy', 'AreaStrategy', 'PerimeterStrategy', 'ShapeCalculator',
]
