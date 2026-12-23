"""Запуск всех семи задач лабораторной №3-4."""
import subprocess
import sys


if __name__ == "__main__":
    for module in ("field", "gen_random", "unique", "sort", "print_result", "cm_timer", "process_data"):
        print("\n" + "=" * 55, flush=True)
        print("Задача:", module, flush=True)
        print("=" * 55, flush=True)
        subprocess.run([sys.executable, "-m", f"lab_python_fp.{module}"], check=True)
