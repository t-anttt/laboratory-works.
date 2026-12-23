"""Telegram-интерфейс к тому же CurrencyBot; зависимости опциональны.

Не храните токен в файлах. Передайте его через переменную окружения BOT_TOKEN.
"""

import os
from currency_bot import CurrencyBot


def run_telegram() -> None:
    try:
        from telegram import Update
        from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
    except ImportError as exc:
        raise SystemExit(
            "Не установлен python-telegram-bot. Выполните: "
            "python3 -m pip install -r requirements-telegram.txt"
        ) from exc

    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit(
            "Не задан BOT_TOKEN. Получите токен у @BotFather и на Mac установите "
            "переменную окружения: export BOT_TOKEN='ВАШ_ТОКЕН'"
        )

    bot = CurrencyBot()

    async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        if update.message is None or update.effective_user is None:
            return
        text = update.message.text or ""
        reply = bot.handle(str(update.effective_user.id), text)
        await update.message.reply_text(reply)

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", on_message))
    application.add_handler(CommandHandler("help", on_message))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_message))
    application.add_handler(MessageHandler(filters.COMMAND, on_message))
    print("Telegram-бот запущен. Для остановки нажмите Ctrl+C.")
    application.run_polling()
