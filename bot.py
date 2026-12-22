import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "PUT_YOUR_NEW_BOT_TOKEN_HERE"

def generate():
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    while True:
        name = ''.join(random.choices(chars, k=4))
        if any(c.isalpha() for c in name) and any(c.isdigit() for c in name):
            return name

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎯 PSN HUNTER\n\n"
        "أرسل /hunt لصيد يوزرات رباعية"
    )

async def hunt(update: Update, context: ContextTypes.DEFAULT_TYPE):
    names = set()
    while len(names) < 50:
        names.add(generate())

    result = "\n".join(f"{n} — غير متحقق" for n in sorted(names))
    await update.message.reply_text("🎯 نتائج الصيد:\n\n" + result)

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("hunt", hunt))
app.run_polling()
