import logging
import sys


def setup_logger():
    """Configures and returns a logger instance."""
    logger = logging.getLogger("ai_gateway")
    logger.setLevel(logging.INFO)

    # Prevent adding duplicate handlers if the function is called again
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(module)s:%(lineno)d - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

logger = setup_logger()