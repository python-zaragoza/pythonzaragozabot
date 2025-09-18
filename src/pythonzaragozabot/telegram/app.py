from telegram import Update
from telegram.ext import Application, ChatMemberHandler, CommandHandler

from pythonzaragozabot.log import logger
from pythonzaragozabot.telegram import handlers


def run(token: str) -> None:
    logger.info("Starting telegram bot...")

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", handlers.start))
    application.add_handler(
        ChatMemberHandler(handlers.greet_chat_members, ChatMemberHandler.CHAT_MEMBER)
    )
    application.run_polling(allowed_updates=[Update.MESSAGE, Update.CHAT_MEMBER])
