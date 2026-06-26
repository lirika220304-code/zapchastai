import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8805832191:AAFm7zdurRO_LWHjOBfB33Zho0lIwjDcOjE"

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 ЗапчастьAI работает!\nПришли любое сообщение или фото.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text or "фото запчасти"
    await update.message.reply_text(f"✅ Получил: {text}\n\n(Пока простой режим, ИИ подключим позже)")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT | filters.PHOTO, handle_message))
    print("✅ Бот запущен на GitHub!")
    app.run_polling(drop_pending_updates=True)

if __name__ == '__main__':
    main()
