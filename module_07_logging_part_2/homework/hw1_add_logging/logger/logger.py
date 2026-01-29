import logging.config
import pathlib
from pathlib import Path


class ColoredFormatter(logging.Formatter):

    grey = '\x1b[36m'
    blue = '\x1b[34m'
    yellow = '\x1b[33m'
    red = '\x1b[31m'
    bold_red = '\x1b[31;1m'
    reset = '\x1b[0m' # to "close" change the color command



    def format(self, record: logging.LogRecord):
        fmt: str = (
                    '%(asctime)s %(levelname)s Logger: %(name)s FileName: %(filename)s,'
                    ' FuncName: %(funcName)s, LineNo: %(lineno)d Message: %(message)s'
                    )

        zformats = {
            logging.DEBUG: self.grey + fmt.strip() + self.reset,
            logging.INFO: self.blue + fmt.strip() + self.reset,
            logging.WARNING: self.yellow.strip() + fmt + self.reset,
            logging.ERROR: self.red + fmt.strip() + self.reset,
            logging.CRITICAL: self.bold_red + fmt.strip() + self.reset,
        }

        log_fmt = zformats.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)


def setup_logging(logger_name: str, log_file_name: str = 'logs/default.log'):

    if Path(log_file_name).parent != '.':
        folder_name: pathlib.Path = Path(log_file_name).resolve().parent
        folder_name.mkdir(parents=True, exist_ok=True)

    logging_config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'colored' : {
                '()': ColoredFormatter,
            },
            'to_file' : {
                'format': '{asctime:s} {levelname} {name} {module}.py {funcName}:{lineno} {message}',
                'style': '{',
            },
        },
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'formatter': 'colored',
                'level': 'DEBUG',
            },
            'file': {
                'class': 'logging.handlers.RotatingFileHandler',
                'formatter': 'to_file',
                'filename': log_file_name,
                'maxBytes': 1024 * 1024 * 5,  # 5MB
                'backupCount': 3,
                'level': 'DEBUG',
                'encoding': 'utf-8',
                'mode': 'a',
            },
            'file_main': {
                'class': 'logging.handlers.RotatingFileHandler',
                'formatter': 'to_file',
                'filename': 'logs/main.log',
                'maxBytes': 1024 * 1024 * 5,  # 5MB
                'backupCount': 3,
                'level': 'DEBUG',
                'encoding': 'utf-8',
                'mode': 'a',
            },
            'file_utils': {
                'class': 'logging.handlers.RotatingFileHandler',
                'formatter': 'to_file',
                'filename': 'logs/utils.log',
                'maxBytes': 1024 * 1024 * 5,  # 5MB
                'backupCount': 3,
                'level': 'DEBUG',
                'encoding': 'utf-8',
                'mode': 'a',
            },
        },
        'loggers': {
            'main': {
                'handlers': ['console', 'file_main'],
                'level': 'DEBUG',
                'propagate': False,
            },
            'utils': {
                'handlers': ['console', 'file_utils'],
                'level': 'DEBUG',
                'propagate': False,
            },
        },
        'root': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    }

    logging.config.dictConfig(logging_config)
    return logging.getLogger(logger_name)

logger_main = setup_logging(logger_name='main', log_file_name='logs/main.log')
logger_main.debug(f'Main logger initialization')

logger_utils = setup_logging(logger_name='utils', log_file_name='logs/utils.log')
logger_utils.debug(f'Utils logger initialization')



if __name__ == '__main__':
    pass
