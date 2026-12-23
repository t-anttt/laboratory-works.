"""Задача 2. Вариант G3: целые случайные числа с заданным шагом."""

import random


def gen_random(num_count, begin, end, step=2):
    """Генерирует num_count чисел из [begin, end] с шагом step.

    Шаг по умолчанию равен 2; при необходимости задаётся четвёртым аргументом.
    Граница end включена (в отличие от обычного randrange).
    """
    if not all(isinstance(x, int) and not isinstance(x, bool) for x in (num_count, begin, end, step)):
        raise TypeError("Количество, границы и шаг должны быть целыми числами")
    if num_count < 0 or begin > end or step <= 0:
        raise ValueError("Требуется num_count >= 0, begin <= end и step > 0")
    for _ in range(num_count):
        yield random.randrange(begin, end + 1, step)


if __name__ == "__main__":
    random.seed(3)  # Только для воспроизводимого примера.
    print("G3, диапазон [1; 10], шаг 3:", list(gen_random(10, 1, 10, step=3)))
    print("Каждое число принадлежит {1, 4, 7, 10}.")
