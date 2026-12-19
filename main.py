import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
WEBHOOK_SECRET = os.environ["WEBHOOK_SECRET"]
BASE_URL = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "¡Hola! Soy ORION AI. Estoy iniciando mi sistema. 🚀"
    )


async def respond(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "He recibido tu mensaje. ORION AI está preparando sus funciones."
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, respond)
    )

    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", "10000")),
        url_path="telegram",
        webhook_url=f"{BASE_URL}/telegram",
        secret_token=WEBHOOK_SECRET,
    )


if __name__ == "__main__":
    main()
