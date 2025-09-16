import logging
import sys

logging.basicConfig(
    handlers=[logging.StreamHandler(sys.stdout)],
    format='%(asctime)s %(levelname)s %(name)s: %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    level=logging.INFO
)
"""
Configures the logging system with default settings:
- Outputs to stdout
- Log format includes timestamp, log level, logger name, and message
- Date format is YYYY-MM-DD HH:MM:SS
- Default log level is INFO
"""


def get_logger(name: str) -> logging.Logger:
    """
    Returns a configured logger instance

    :param name: Logger name (usually __name__ of the module)
    :return: Configured logging.Logger instance
    """
    return logging.getLogger(name)
