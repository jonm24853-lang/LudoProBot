
import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo
)
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")

logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🎲 أهلاً بك في Ludo Pro Online!\n\n"
        "استعد للمنافسة مع أصدقائك واللاعبين حول العالم.\n\n"
        "🏆 غرف لعب\n"
        "🎮 منافسات جماعية\n"
        "⭐ نقاط ومستويات\n\n"
    )

    if WEBAPP_URL and WEBAPP_URL.startswith("https://"):
        keyboard = [[
            InlineKeyboardButton(
                "🎮 ابدأ اللعب",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        text += "اضغط الزر لفتح اللعبة:"
    else:
        reply_markup = None
        text += "🚧 اللعبة قيد التجهيز. انتظرونا!"

    await update.message.reply_text(
        text,
        reply_markup=reply_markup
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎲 Ludo Pro Online\n"
        "استخدم /start لفتح القائمة الرئيسية."
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("Ludo Pro Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
