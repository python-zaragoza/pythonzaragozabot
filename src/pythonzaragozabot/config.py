import os

from dotenv import load_dotenv

load_dotenv()


_default_greetings_msg_template = "Greetings $user!"


def telegram_bot_token() -> str | None:
    return os.environ.get("TELEGRAM_BOT_TOKEN")


def log_level() -> str | None:
    return os.environ.get("LOG_LEVEL")


def greetings_msg_template() -> str:
    template = os.environ.get("GREETINGS_MSG_TEMPLATE")
    if not template:
        return _default_greetings_msg_template

    return template
