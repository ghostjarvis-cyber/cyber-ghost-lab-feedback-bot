import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = int(os.getenv("ADMIN_CHAT_ID", "0"))

THANK_YOU_MESSAGE = (
    "আপনার মূল্যবান মেসেজের জন্য অসংখ্য ধন্যবাদ! 📩 "
    "আপনার পাঠানো তথ্য/ফাইলটি রিসিভ করা হয়েছে। খুব শীঘ্রই তা পর্যালোচনা করে ব্যবস্থা নেওয়া হবে।"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "স্বাগতম! আপনার মেসেজ, ছবি বা ভয়েস এখানে পাঠান—আমি পৌঁছে দেব। 💬"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    if ADMIN_CHAT_ID:
        await context.bot.forward_message(
            chat_id=ADMIN_CHAT_ID,
            from_chat_id=update.message.chat_id,
            message_id=update.message.message_id,
        )

    await update.message.reply_text(THANK_YOU_MESSAGE)

def main():
    if not BOT_TOKEN or not ADMIN_CHAT_ID:
        raise ValueError("BOT_TOKEN এবং ADMIN_CHAT_ID ঠিকমতো সেট করতে হবে!")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_message))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
