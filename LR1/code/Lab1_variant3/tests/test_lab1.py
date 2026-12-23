"""Проверка всех трёх решений ЛР №1."""
import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import lab1_functional as functional
import lab1_oop as oop
import lab1_procedural as procedural


class SolverTests(unittest.TestCase):
    def _solutions(self, a, b, c):
        return [procedural.solve_equation(a, b, c)[1],
                oop.BiquadraticEquation(a, b, c).solve(),
                functional.solve_equation(a, b, c)[1]]

    def check_all(self, a, b, c, expected):
        for result in self._solutions(a, b, c):
            with self.subTest(a=a, b=b, c=c, result=result):
                if expected is None:
                    self.assertIsNone(result)
                else:
                    self.assertEqual(len(result), len(expected))
                    for actual, want in zip(result, expected):
                        self.assertAlmostEqual(actual, want, places=9)

    def test_four_roots(self):
        self.check_all(1, -5, 4, [-2, -1, 1, 2])

    def test_two_roots(self):
        self.check_all(1, 0, -1, [-1, 1])

    def test_no_real_roots(self):
        self.check_all(1, 0, 1, [])

    def test_zero_double_root(self):
        self.check_all(1, 0, 0, [0])

    def test_positive_repeated_y(self):
        self.check_all(1, -2, 1, [-1, 1])

    def test_negative_repeated_y(self):
        self.check_all(1, 2, 1, [])

    def test_zero_a_both_roots(self):
        self.check_all(0, 1, -4, [-2, 2])

    def test_zero_a_and_b_no_roots(self):
        self.check_all(0, 0, 5, [])

    def test_zero_identity(self):
        self.check_all(0, 0, 0, None)

    def test_invalid_cli_and_prompt(self):
        for filename in ("lab1_procedural.py", "lab1_oop.py", "lab1_functional.py"):
            proc = subprocess.run(
                [sys.executable, str(ROOT / filename), "abc", "-5", "4"],
                input="1\n", text=True, capture_output=True, check=True,
            )
            self.assertIn("Некорректное значение A", proc.stdout)
            self.assertIn("x4 = 2", proc.stdout)

    def test_interactive_mode(self):
        for filename in ("lab1_procedural.py", "lab1_oop.py", "lab1_functional.py"):
            proc = subprocess.run(
                [sys.executable, str(ROOT / filename)],
                input="1\n-5\n4\n", text=True, capture_output=True, check=True,
            )
            self.assertIn("Дискриминант D = 9", proc.stdout)
            self.assertIn("x1 = -2", proc.stdout)

    def test_discriminant(self):
        self.assertEqual(procedural.solve_equation(1, -5, 4)[0], 9)
        self.assertEqual(oop.BiquadraticEquation(1, -5, 4).discriminant, 9)
        self.assertEqual(functional.solve_equation(1, -5, 4)[0], 9)


if __name__ == "__main__":
    unittest.main()
