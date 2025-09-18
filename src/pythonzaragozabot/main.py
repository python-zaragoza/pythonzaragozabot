from telegram import ForceReply, Update
from telegram.ext import Application, CommandHandler, ContextTypes

from pythonzaragozabot import config
from pythonzaragozabot.log import logger


async def start(update: Update, _context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    if not user:
        return

    if not update.message:
        return

    logger.info(f"Start executed by: {user.username} ({user.id})")

    await update.message.reply_html(
        rf"Hi {user.mention_html()}!",
        reply_markup=ForceReply(selective=True),
    )


def main() -> None:
    logger.info("Starting pythonzaragoza bot...")

    token = config.bot_token()
    assert token

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.run_polling(allowed_updates=Update.ALL_TYPES)
