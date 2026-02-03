from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "7725316637:AAG_gN8OloZIsMNCqzlwVe4jj2DDiYUlyH0"

# سور بسيطة للتجربة
surahs = {
    "الفاتحة": "001",
    "البقرة": "002",
    "آل عمران": "003",
    "النساء": "004",
    "المائدة": "005"
}

# القارئ (السديس)
reciter = "Abdurrahmaan_As-Sudais"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً بك!\n\nاكتب اسم السورة مثل: الفاتحة"
    )


async def send_surah(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text.strip()

    if name not in surahs:
        await update.message.reply_text("❌ السورة غير موجودة، حاول كتابة الاسم بشكل صحيح")
        return

    surah_number = surahs[name]

    audio_url = f"https://everyayah.com/data/{reciter}/Complete_Murattal/{surah_number}.mp3"

    await update.message.reply_audio(audio=audio_url, title=f"سورة {name}")


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, send_surah))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
