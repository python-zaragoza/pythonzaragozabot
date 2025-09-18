from telegram import Update
from telegram.ext import Application, ChatMemberHandler, CommandHandler

from pythonzaragozabot import config, handlers
from pythonzaragozabot.log import logger


def main() -> None:
    logger.info("Starting pythonzaragoza bot...")

    token = config.bot_token()
    assert token

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", handlers.start))
    application.add_handler(
        ChatMemberHandler(handlers.greet_chat_members, ChatMemberHandler.CHAT_MEMBER)
    )
    application.run_polling(allowed_updates=[Update.MESSAGE, Update.CHAT_MEMBER])
