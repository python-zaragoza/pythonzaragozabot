from pythonzaragozabot import config
from pythonzaragozabot.telegram import app as telegram_app


def main() -> None:
    token = config.telegram_bot_token()
    assert token

    telegram_app.run(token)
