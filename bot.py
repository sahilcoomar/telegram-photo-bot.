import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
OWNER_CHAT_ID = int(os.environ.get("OWNER_CHAT_ID"))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📸 Kripya camera se ek photo bhejein, main use forward kar dunga.")

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    photo = update.message.photo[-1]
    file = await photo.get_file()
    await file.download_to_drive("incoming.jpg")

    caption = f"📸 {user.full_name} (@{user.username}) | ID: {user.id}"
    with open("incoming.jpg", "rb") as f:
        await context.bot.send_photo(chat_id=OWNER_CHAT_ID, photo=f, caption=caption)

    await update.message.reply_text("✅ Photo bhej di gayi.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
app.run_polling()
