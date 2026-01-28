import platform

from logging_code_guy import logger

log = logger.get_logger(f"{platform.node()} - Some System")

log.info("Something went wrong!")
