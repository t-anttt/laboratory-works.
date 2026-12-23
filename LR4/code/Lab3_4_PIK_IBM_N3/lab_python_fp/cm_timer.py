"""Задача 6. Два контекстных менеджера времени выполнения."""

from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    """Контекстный менеджер в виде класса."""

    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"time: {perf_counter() - self.start:.6f} с")
        return False  # Исключения не подавляем.


@contextmanager
def cm_timer_2():
    """Контекстный менеджер через contextlib."""
    start = perf_counter()
    try:
        yield
    finally:
        print(f"time: {perf_counter() - start:.6f} с")


if __name__ == "__main__":
    print("Реализация через класс:")
    with cm_timer_1():
        sleep(0.05)
    print("Реализация через contextlib:")
    with cm_timer_2():
        sleep(0.05)
