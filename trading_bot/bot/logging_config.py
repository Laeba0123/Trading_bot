import logging
import os


def setup_logger():

    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger("trading_bot")

    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    # Main log
    main_handler = logging.FileHandler(
        "logs/trading_bot.log"
    )
    main_handler.setFormatter(formatter)

    # Error log
    error_handler = logging.FileHandler(
        "logs/errors.log"
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    logger.addHandler(main_handler)
    logger.addHandler(error_handler)

    return logger