import sys
import logging
from pythonzaragozabot import config

DEFAULT_LOG_LEVEL = logging.DEBUG
FORMAT = "%(asctime)s.%(msecs)03d: [%(levelname)s][%(filename)s:%(lineno)s - %(funcName)s()] - %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

formatter = logging.Formatter(fmt=FORMAT, datefmt=DATE_FORMAT)

console_handler = logging.StreamHandler(stream=sys.stdout)
console_handler.setFormatter(formatter)

logger = logging.getLogger("pythonzaragozabot")
logger.addHandler(console_handler)
logger.setLevel(config.log_level() or DEFAULT_LOG_LEVEL)
