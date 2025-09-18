from telegram import ChatMember, ChatMemberUpdated, ForceReply, Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from pythonzaragozabot import config, handlers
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


def _member_joined(
    chat_member_update: ChatMemberUpdated,
) -> bool | None:
    logger.debug(f"Chat member update: {chat_member_update}")

    status_change = chat_member_update.difference().get("status")
    if status_change is None:
        return None

    old_status, new_status = status_change

    return old_status == ChatMember.LEFT and new_status != ChatMember.LEFT


async def greet_chat_members(
    update: Update, _context: ContextTypes.DEFAULT_TYPE
) -> None:
    if not update.chat_member or not update.effective_chat:
        return

    has_joined = _member_joined(update.chat_member)
    if has_joined is None:
        logger.error("could not determine if member joined")
        return

    member_name = update.chat_member.new_chat_member.user.mention_html()

    if not has_joined:
        return

    greetings = handlers.greetings_message(member_name, config.greetings_msg_template())
    if not greetings:
        return

    await update.effective_chat.send_message(
        greetings,
        parse_mode=ParseMode.HTML,
    )
