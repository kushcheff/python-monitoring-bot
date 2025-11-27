from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from fake_sensor import get_temperature
from logger import get_logger

log = get_logger("bot")

TOKEN = "8469987572:AAFPlsvBSg08Fqi0i3Qm3SC9rm4EsUEWRJM"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я бот-помощник.")

async def temp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    t = get_temperature()
    await update.message.reply_text(f"Температура: {t} °C")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("temp", temp))

    log.info("Бот запущен")
    app.run_polling()   # <-- Главное: синхронный запуск

if __name__ == "__main__":
    main()

