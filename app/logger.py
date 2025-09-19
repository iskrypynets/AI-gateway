import logging
import sys


def setup_logger():
    """Налаштовує та повертає екземпляр логера."""
    logger = logging.getLogger("ai_gateway")
    logger.setLevel(logging.INFO)

    # Запобігаємо дублюванню хендлерів, якщо функція викликається повторно
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(module)s:%(lineno)d - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

logger = setup_logger()