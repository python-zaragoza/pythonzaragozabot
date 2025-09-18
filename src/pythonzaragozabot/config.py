import os

from dotenv import load_dotenv

load_dotenv()


def telegram_bot_token() -> str | None:
    return os.environ.get("TELEGRAM_BOT_TOKEN")


def log_level() -> str | None:
    return os.environ.get("LOG_LEVEL")
