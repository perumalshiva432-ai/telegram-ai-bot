from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 வணக்கம்!\n\n"
        "நான் உங்கள் AI Bot.\n"
        "விரைவில் /image மற்றும் /video வசதிகள் சேர்க்கப்படும்."
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
