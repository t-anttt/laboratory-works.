"""Задача 3. Итератор Unique, вариант U3: +n и -n считаются дублями."""


class Unique:
    """Выдаёт первые встреченные уникальные значения без их изменения."""

    def __init__(self, items, **kwargs):
        self._iterator = iter(items)  # Может принимать список или генератор.
        self._ignore_case = kwargs.pop("ignore_case", False)
        if kwargs:
            raise TypeError("Неизвестные параметры: " + ", ".join(kwargs))
        if not isinstance(self._ignore_case, bool):
            raise TypeError("ignore_case должен быть bool")
        self._seen_hashable = set()
        self._seen_unhashable = []

    def __iter__(self):
        return self

    def _key(self, value):
        # Вариант U3: 1 и -1 считаются равными, сохраняем первый оригинал.
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return abs(value)
        if isinstance(value, str) and self._ignore_case:
            return value.casefold()
        return value

    def __next__(self):
        while True:
            value = next(self._iterator)  # StopIteration завершает обход.
            key = self._key(value)
            try:
                if key in self._seen_hashable:
                    continue
                self._seen_hashable.add(key)
            except TypeError:
                # Для нехешируемых значений, например списков.
                if key in self._seen_unhashable:
                    continue
                self._seen_unhashable.append(key)
            return value


if __name__ == "__main__":
    try:
        from .gen_random import gen_random
    except ImportError:
        from gen_random import gen_random

    print("U3:", list(Unique([1, -1, 2, -2, -3, 3, 5, -5, 0])))
    print("Регистр по умолчанию:", list(Unique(["a", "A", "a"])))
    print("ignore_case=True:", list(Unique(["a", "A", "b", "B"], ignore_case=True)))
    print("Генератор как вход:", list(Unique(gen_random(8, -3, 3, step=3))))
