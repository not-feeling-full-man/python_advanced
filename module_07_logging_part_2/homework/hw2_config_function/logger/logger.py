import logging.config
import sys

class CustomFormatter(logging.Formatter):

    def format(self, record: logging.LogRecord):
        fmt: str = '%(levelname)s %(name)s %(asctime)s %(lineno)d %(message)s'

        formatter = logging.Formatter(fmt)
        return formatter.format(record)

stream_handler = logging.StreamHandler(sys.stdout)
stream_handler.setFormatter(CustomFormatter())

logging.basicConfig(
    level='DEBUG',
    handlers=[stream_handler]
    )

logger_main = logging.getLogger(name='main')
logger_main.propagate = True
logger_main.debug(f'Main logger initialization')


logger_utils = logging.getLogger(name='utils')
logger_utils.propagate = True
logger_utils.debug(f'Utils logger initialization')
