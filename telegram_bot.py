"""
Telegram auto-responder bot.

Listens for:
- Any message that @-mentions the bot
- Any reply to one of the bot's own messages

and sends a response back in the same chat.

Setup:
1. pip install -r requirements.txt
2. Set the BOT_TOKEN environment variable to your bot's token
   (the same one AnythingMCP is using for @Clearxj_bot — get it from BotFather
   if you need to look it up again: message @BotFather -> /mybots -> your bot
   -> API Token).
3. Run: python telegram_bot.py

The bot keeps running and polling Telegram for new messages until you stop it
(Ctrl+C) or it crashes. For real 24/7 uptime, run it on a server instead of
your own laptop — see README.md for options.
"""

import logging
import os

from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Put your bot token here as a fallback, or (safer) set it as an
# environment variable called BOT_TOKEN before running this script.
BOT_TOKEN = os.environ.get("BOT_TOKEN", "PUT_YOUR_BOT_TOKEN_HERE")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Reply when the bot is mentioned or when someone replies to its message."""
    message = update.effective_message
    if message is None or message.text is None:
        return

    bot_username = context.bot.username  # e.g. "Clearxj_bot"
    text = message.text

    was_mentioned = f"@{bot_username}".lower() in text.lower()
    was_replied_to = (
        message.reply_to_message is not None
        and message.reply_to_message.from_user is not None
        and message.reply_to_message.from_user.id == context.bot.id
    )

    if not (was_mentioned or was_replied_to):
        return

    sender = message.from_user.first_name if message.from_user else "there"

    # --- Customize this reply logic however you like ---
    reply_text = f"Hey {sender}, I saw your message! (This is an automated reply.)"
    # -----------------------------------------------------

    await message.reply_text(reply_text)
    logger.info("Replied to %s in chat %s", sender, message.chat_id)


def main() -> None:
    if BOT_TOKEN == "PUT_YOUR_BOT_TOKEN_HERE":
        raise SystemExit(
            "Set the BOT_TOKEN environment variable, or edit telegram_bot.py "
            "and paste your token in directly."
        )

    application = Application.builder().token(BOT_TOKEN).build()

    # Listen to text messages in groups and private chats (not channel posts).
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Bot is starting polling...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
