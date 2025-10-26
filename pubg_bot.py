from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salam! 👋 PUBG UC hyzmatyna hoş geldiň!")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"Sen ýazdyň: {text}")

app = ApplicationBuilder().token("8129628543:AAFxMVYOLo63ErPIxmRGycjJ9bPS1U8Y804").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

print("🤖 Bot işleýär...")
app.run_polling()
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# 🧩 Şu ýere öz TOKEN-ni goý (BotFather-dan alan)
TOKEN = "8129628543:AAFxMVYOLo63ErPIxmRGycjJ9bPS1U8Y804"

# /start komandasy
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["💎 Купить UC", "💰 Узнать цену"],
        ["📞 Поддержка"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "👋 Привет! Добро пожаловать в 