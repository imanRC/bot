import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging to see errors in your terminal
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# Function to handle the /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Hi! I am an Echo Bot. Type anything and I will repeat it!")

# Function to repeat the text back to the user
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_text = update.message.text
    await update.message.reply_text(user_text)

def main() -> None:
    # Insert the token you got from @BotFather here
    TOKEN = "8966992609:AAF2VQ2yEJcQIrDnSb8gQMVfPnwpL7qOSV0"

    # Create the Application and pass it your bot's token.
    application = Application.builder().token(TOKEN).build()

    # Register the command handler for /start
    application.add_handler(CommandHandler("start", start))

    # Register the message handler for text messages (filters out commands)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Run the bot until you press Ctrl-C
    print("Bot is starting... Press Ctrl+C to stop.")
    application.run_polling()

if __name__ == "__main__":
    main()
