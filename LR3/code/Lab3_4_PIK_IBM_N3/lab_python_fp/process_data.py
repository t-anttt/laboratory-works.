"""Задача 7. P3: цепочка f1 -> f2 -> f3 -> f4 для вакансий.

Запуск: python3 -m lab_python_fp.process_data [путь_к_JSON]
Без аргументов используется демонстрационный data_light.json рядом с файлом.
"""

import json
import random
import sys
from pathlib import Path

try:
    from .cm_timer import cm_timer_1
    from .field import field
    from .print_result import print_result
    from .unique import Unique
except ImportError:  # Для запуска файла напрямую из VS Code.
    from cm_timer import cm_timer_1
    from field import field
    from print_result import print_result
    from unique import Unique


@print_result
def f1(arg):
    """Неповторяющиеся названия длиной > 10, сортировка по алфавиту."""
    return sorted((title for title in Unique(field(arg, "job-name")) if isinstance(title, str) and len(title) > 10), key=str.casefold)


@print_result
def f2(arg):
    """Отобрать вакансии, начинающиеся со слова 'разработчик'."""
    return list(filter(lambda title: title.casefold().startswith("разработчик"), arg))


@print_result
def f3(arg):
    """Дополнить названия требованием английского языка."""
    return list(map(lambda title: title + " со знанием английского", arg))


@print_result
def f4(arg):
    """Объединить название и целую зарплату из N(150000, 20000)."""
    titles = list(arg)
    return list(zip(titles, (round(random.gauss(150000, 20000)) for _ in titles)))


def load_data(path):
    with open(path, "r", encoding="utf-8") as source:
        data = json.load(source)
    if not isinstance(data, list) or not all(isinstance(x, dict) for x in data):
        raise ValueError("JSON должен содержать список словарей вакансий")
    return data


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("data_light.json")
    if not path.is_file():
        raise FileNotFoundError(f"Не найден файл вакансий: {path}")
    data = load_data(path)
    print(f"Прочитано вакансий: {len(data)}; файл: {path.name}")
    with cm_timer_1():
        result = f4(f3(f2(f1(data))))
    print(f"Итог: {len(result)} подходящих названий вакансий")
    return result


if __name__ == "__main__":
    main()
