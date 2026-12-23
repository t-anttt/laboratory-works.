"""Реализация шагов BDD в фреймворке behave."""

import math
from behave import given, when, then
from lab_python_patterns import ShapeFactory, LabeledFigure, ShapeCalculator, PerimeterStrategy


@given('задан круг радиуса {radius:d}')
def step_circle(context, radius):
    context.kind = "круг"
    context.params = {"radius": radius}


@given('задан прямоугольник со сторонами {width:d} и {height:d}')
def step_rectangle(context, width, height):
    context.kind = "прямоугольник"
    context.params = {"width": width, "height": height}


@given('задан треугольник со сторонами {a:d} {b:d} и {c:d}')
def step_triangle(context, a, b, c):
    context.kind = "треугольник"
    context.params = {"a": a, "b": b, "c": c}


@when('фабрика создаёт выбранную фигуру')
def step_create(context):
    context.figure = ShapeFactory.create(context.kind, **context.params)


@when('стратегия вычисления переключена на периметр')
def step_strategy(context):
    context.calculator = ShapeCalculator(PerimeterStrategy())


@when('к фигуре добавлена метка {label}')
def step_wrap(context, label):
    context.figure = LabeledFigure(context.figure, label)


@when('пользователь пытается создать фигуру')
def step_try_invalid(context):
    try:
        context.figure = ShapeFactory.create(context.kind, **context.params)
        context.error = None
    except ValueError as exc:
        context.error = exc


@then('площадь равна {expected:f}')
def step_area(context, expected):
    assert math.isclose(context.figure.area(), expected, rel_tol=1e-8, abs_tol=1e-8)


@then('периметр равен {expected:f}')
def step_perimeter(context, expected):
    assert math.isclose(context.figure.perimeter(), expected, rel_tol=1e-8, abs_tol=1e-8)


@then('результат стратегии равен {expected:f}')
def step_result(context, expected):
    assert math.isclose(context.calculator.calculate(context.figure), expected, rel_tol=1e-8)


@then('описание содержит метку {label}')
def step_label(context, label):
    assert f"[{label}]" in str(context.figure)


@then('появляется ошибка неверных размеров')
def step_error(context):
    assert isinstance(context.error, ValueError)
