"""Запуск бота-конвертера: консоль, демонстрация или Telegram.

Примеры:
  python3 main.py 3
  python3 main.py 3 --demo
  python3 main.py 3 --telegram
"""

import argparse
from currency_bot import CurrencyBot


def run_console() -> None:
    bot = CurrencyBot()
    user_id = "1"
    print("Консольный валютный бот — вариант 3 (фиксированные УЧЕБНЫЕ курсы).")
    print("Можно писать /start, /help и :user 2 для смены пользователя, :exit для выхода.")
    print("БОТ:", bot.handle(user_id, "/start"))
    while True:
        try:
            message = input(f"Пользователь {user_id}> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nЗавершено.")
            break
        if message == ":exit":
            print("Завершено.")
            break
        if message.startswith(":user "):
            new_user_id = message[len(":user "):].strip()
            if not new_user_id:
                print("Введите идентификатор после :user (например, :user 2).")
            else:
                user_id = new_user_id
                print(f"Переключено на пользователя {user_id}. Состояние: {bot.get_state(user_id).name}")
            continue
        print("БОТ:", bot.handle(user_id, message))


def run_demo() -> None:
    bot = CurrencyBot()
    messages = [
        ("Аня", "/start"),
        ("Аня", "ошибка"),
        ("Аня", "1"),
        ("Борис", "/start"),
        ("Аня", "не число"),
        ("Аня", "10"),
        ("Аня", "что теперь"),
        ("Аня", "ещё раз"),
        ("Аня", "5,5"),
        ("Аня", "другая пара"),
        ("Аня", "2"),
        ("Аня", "3"),
        ("Аня", "/help"),
        ("Борис", "4"),
        ("Борис", "2"),
    ]
    for user_id, message in messages:
        print(f"\n[{user_id}] {message}")
        print("БОТ:", bot.handle(user_id, message))
        print("Состояние:", bot.get_state(user_id).name)


def main() -> None:
    parser = argparse.ArgumentParser(description="Лабораторная №6: бот-конвертер валют (вариант 3)")
    parser.add_argument("variant", type=int, nargs="?", default=3, help="номер варианта (только 3)")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--demo", action="store_true", help="показать все переходы и обработку ошибок")
    modes.add_argument("--telegram", action="store_true", help="запустить Telegram-бота")
    args = parser.parse_args()
    if args.variant != 3:
        parser.error("Этот проект реализует вариант 3; используйте: python3 main.py 3")
    if args.telegram:
        from telegram_adapter import run_telegram
        run_telegram()
    elif args.demo:
        run_demo()
    else:
        run_console()


if __name__ == "__main__":
    main()
