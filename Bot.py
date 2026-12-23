import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 مرحبا بك في CrashRadar AI\n\n"
        "أرسل مضاعفات Aviator السابقة مفصولة بمسافة.\n"
        "مثال: 1.20 2.50 1.05 4.30"
    )

async def analyze(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        values = [
            float(x.replace(",", "."))
            for x in update.message.text.split()
        ]

        if not values or any(x < 1 for x in values):
            raise ValueError()

        avg = sum(values) / len(values)
        low = sum(x < 2 for x in values)
        high = sum(x >= 2 for x in values)

        await update.message.reply_text(
            f"📊 CrashRadar AI\n\n"
            f"عدد النتائج: {len(values)}\n"
            f"المتوسط: {avg:.2f}x\n"
            f"أقل من 2x: {low}\n"
            f"2x أو أكثر: {high}\n\n"
            "⚠️ هذه إحصائيات تاريخية وليست توقعاً مضموناً للجولة القادمة."
        )
    except ValueError:
        await update.message.reply_text(
            "أرسل أرقاماً صحيحة مثل: 1.20 2.50 3.10"
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, analyze))
    app.run_polling()

if __name__ == "__main__":
    main()
