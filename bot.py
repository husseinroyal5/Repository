import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import openai
import os

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai.api_key = OPENAI_API_KEY

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 أهلاً بك! أرسل لي شارت (صورة) للذهب XAU/USD أو البتكوين BTC/USD وسأقوم بتحليله بـ 40 مدرسة تحليلية.")

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        file = await update.message.photo[-1].get_file()
        file_path = await file.download_to_drive("chart.jpg")

        response = openai.ChatCompletion.create(
            model="gpt-5-vision-preview",
            messages=[
                {"role": "system", "content": "أنت خبير تحليل فني وزمني للذهب (XAU/USD) والبتكوين (BTC/USD). حلل الشارت باستخدام 40 مدرسة تحليلية كما هو مطلوب."},
                {"role": "user", "content": [
                    {"type": "text", "text": "حلل هذه الصورة وفقًا للتعليمات"},
                    {"type": "image_url", "image_url": {"url": f"chart.jpg"}}
                ]}
            ]
        )

        analysis = response["choices"][0]["message"]["content"]
        await update.message.reply_text(analysis)

    except Exception as e:
        await update.message.reply_text(f"⚠️ خطأ: {str(e)}")

def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.run_polling()

if __name__ == "__main__":
    main()
