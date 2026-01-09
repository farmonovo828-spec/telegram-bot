from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# ----- CONFIG -----
BOT_TOKEN = "7842723572:AAFDaDwSBhLkspo1lmm2aBDnqTgtFvzBpZE"  # Your bot token
GROUP_CHAT_ID = 676743159                                      # Your private group chat ID
GROUP_LINK = "https://t.me/+1t01A29nK0ozMWIy"                 # Your private group link
# ------------------

# /start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"ASSALOMU ALEYKUM BARCHA MATEMATIKLAR UCHUN BEPUL SAT! 👋\n\n"
        f"Agar siz ham Xalqaro Matematika o'qituvchisining Bepul SAT darslariga qatnashib 50% ustama olmoqchi bo'lsangiz,quyidagi guruh aynan siz uchun.\n"
        f"Qo'shiling: {GROUP_LINK}"
    )

# Reply to any text message
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"👋 Please join our private group to access free SAT lessons:\n"
        f"{GROUP_LINK}"
    )

# Main function
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), echo))

    # Start the bot
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
