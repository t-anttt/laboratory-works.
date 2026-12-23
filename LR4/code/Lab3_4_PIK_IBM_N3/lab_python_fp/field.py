"""Задача 1. Генератор полей из списка словарей (тема ЛР2: фигуры)."""


def field(items, *args):
    """Выдаёт значения одного поля или словари по нескольким полям.

    Поля со значением None пропускаются. Ключей должно быть хотя бы один.
    """
    assert len(args) > 0, "Нужно указать хотя бы одно поле"
    for item in items:
        if len(args) == 1:
            value = item.get(args[0])
            if value is not None:
                yield value
        else:
            result = {key: item[key] for key in args if item.get(key) is not None}
            if result:
                yield result


if __name__ == "__main__":
    # Тема взята из варианта 3 лабораторной №2: круг, прямоугольник, треугольник.
    figures = [
        {"фигура": "Круг", "площадь": 28.27, "цвет": "синий"},
        {"фигура": "Прямоугольник", "площадь": 12, "цвет": None},
        {"фигура": "Треугольник", "площадь": 6, "цвет": "красный"},
    ]
    print("Одно поле:", list(field(figures, "фигура")))
    print("Несколько полей:", list(field(figures, "фигура", "цвет")))
    print("Пропуск None:", list(field(figures, "цвет")))
