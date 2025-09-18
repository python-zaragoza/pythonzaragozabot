from string import Template

from pythonzaragozabot.log import logger


def greetings_message(user: str, template: str) -> str | None:
    t = Template(template)

    try:
        ret = t.substitute(user=user)
    except KeyError as e:
        logger.error(f"could not generate greetings message: {e}")

        return None

    return ret
