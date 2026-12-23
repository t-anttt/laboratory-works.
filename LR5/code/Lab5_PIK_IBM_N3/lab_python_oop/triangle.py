"""Треугольник; проверка неравенства треугольника, формула Герона."""

from math import sqrt
from .figure import Figure


class Triangle(Figure):
    def __init__(self, a: float, b: float, c: float) -> None:
        super().__init__("Треугольник")
        a, b, c = self._check_sides(a, b, c)
        # Атрибуты закрытые; доступ к ним осуществляется через properties.
        self.__a = a
        self.__b = b
        self.__c = c

    @classmethod
    def _check_sides(cls, a: float, b: float, c: float) -> tuple[float, float, float]:
        a = cls.check_positive(a, "Сторона a")
        b = cls.check_positive(b, "Сторона b")
        c = cls.check_positive(c, "Сторона c")
        if not (a + b > c and a + c > b and b + c > a):
            raise ValueError("Треугольника с такими сторонами не существует.")
        return a, b, c

    @property
    def a(self) -> float:
        return self.__a

    @a.setter
    def a(self, value: float) -> None:
        a, _, _ = self._check_sides(value, self.b, self.c)
        self.__a = a

    @property
    def b(self) -> float:
        return self.__b

    @b.setter
    def b(self, value: float) -> None:
        _, b, _ = self._check_sides(self.a, value, self.c)
        self.__b = b

    @property
    def c(self) -> float:
        return self.__c

    @c.setter
    def c(self, value: float) -> None:
        _, _, c = self._check_sides(self.a, self.b, value)
        self.__c = c

    def perimeter(self) -> float:
        return self.a + self.b + self.c

    def area(self) -> float:
        # Формула Герона: S = sqrt(p * (p-a) * (p-b) * (p-c)), p=P/2.
        p = self.perimeter() / 2
        return sqrt(max(0.0, p * (p - self.a) * (p - self.b) * (p - self.c)))

    def scale(self, factor: float) -> None:
        factor = self.check_positive(factor, "Коэффициент масштаба")
        # Обновляем три поля вместе, чтобы временно не нарушать неравенство.
        self.__a *= factor
        self.__b *= factor
        self.__c *= factor

    def __str__(self) -> str:
        return f"{super().__str__()} (a = {self.a:g}, b = {self.b:g}, c = {self.c:g})"
