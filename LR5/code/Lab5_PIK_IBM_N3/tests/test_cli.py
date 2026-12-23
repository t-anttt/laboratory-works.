"""Проверки работы всей программы через запуск из командной строки."""

import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_demo_cli():
    result = subprocess.run([sys.executable, "main.py", "3"], cwd=ROOT,
                            text=True, capture_output=True, check=True)
    text = result.stdout
    assert "Вариант 3" in text
    assert "Фабричный метод" in text
    assert "Стратегия" in text
    assert "Декоратор" in text
    assert "28.27" in text
    assert "18.85" in text
    assert "12.00" in text
    assert "14.00" in text


def test_interactive_selection():
    result = subprocess.run([sys.executable, "main.py", "--interactive"], cwd=ROOT,
                            input="2\n3\n4\n0\n", text=True, capture_output=True, check=True)
    assert "Площадь: 12.00" in result.stdout
    assert "Периметр: 14.00" in result.stdout


def test_default_variant_is_three():
    result = subprocess.run([sys.executable, "main.py"], cwd=ROOT,
                            text=True, capture_output=True, check=True)
    assert "Вариант 3" in result.stdout
