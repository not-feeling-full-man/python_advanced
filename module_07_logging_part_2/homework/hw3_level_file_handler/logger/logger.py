import logging.handlers
import logging.config

from pathlib import Path


def initialize_log_for_logger() -> logging.Logger:
    # to make log for logger module. only to file at the same folder
    logger_self = logging.getLogger(name='logger_log')
    logger_self.setLevel('DEBUG')
    logger_self.handlers = []

    logger_self_formatter = logging.Formatter(
                    fmt='%(asctime)s %(levelname)s %(name)s Function:%(funcName)s LineNo:%(lineno)d Message:%(message)s'
                    )

    logger_self_handler = logging.FileHandler(
        filename='logger/self_logger.log',
        mode='a',
        encoding='utf-8',
        )

    logger_self_handler.setFormatter(logger_self_formatter)
    logger_self.addHandler(logger_self_handler)
    logger_self.propagate = False
    logger_self.info(f'------>>>>>Logging for loger module - initialization done<<<<--------')
    return logger_self

logger_self = initialize_log_for_logger()

class ColoredFormatter(logging.Formatter):
    """
    Custom formatter - change color for messages depending on message level
    Mostly useful for console view of the logs.
    see colors for ANSI - https://en.wikipedia.org/wiki/ANSI_escape_code
    """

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

class SplitLogsHandler(logging.Handler):
    """
    Class for customer handler to save log messages to different log files based on message level
    """

    folder_name_for_logs: str = 'logs'
    folder_for_logs: Path = Path().resolve().joinpath(folder_name_for_logs)


    def __init__(self):
        super().__init__()
        logger_self.debug(f'__init__ for SplitLogsHandler. Self: {self}')

        # create folder for logs if it doesn`t exist
        self.folder_for_logs.mkdir(parents=True, exist_ok=True)

    def emit(self, record: logging.LogRecord) -> None:
        logger_self.debug(f'Emit for SplitLogsHandler')
        message = self.format(record=record)
        logger_self.debug(f'Message: {message}')
        logger_self.debug(f'Type message: {type(message)}')
        logger_self.debug(f'Message levelno: {record.levelno} == {record.levelname}')

        z_log_file_name = f'{self.folder_name_for_logs}/calc_{record.levelname.lower()}.log'

        logger_self.debug(f'log file name: {z_log_file_name}')

        self.__save_msg_to_logfile(file_name=z_log_file_name, message=message)

    @staticmethod
    def __save_msg_to_logfile(file_name: str, message):
        logger_self.debug(f'Save log message')
        try:
            with open(file=file_name, mode='a', encoding='utf-8') as zlog:
                zlog.write(message + '\n')
        except OSError as exc:
            logger_self.error(f'OS Error occurred during saving message to file {file_name}. Error: {exc}')
        except Exception as exc:
            logger_self.error(f'Unspecified error occurred during saving message to file {file_name}. Error: {exc}')
        else:
            logger_self.info(f'Message successfully added to log file {file_name}.')


LOGGING_CONFIG = {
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
            'stream': 'ext://sys.stdout',
            'formatter': 'colored',
            'level': 'DEBUG',
        },
        'file': {
            '()': SplitLogsHandler,
            'formatter': 'to_file',
            'level': 'DEBUG',
        },
    },
    'loggers': {
        'calc': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}


def return_logger() -> logging.Logger | None:

    try:
        logger_self.debug(f'Main logger initialization from dict')
        logging.config.dictConfig(LOGGING_CONFIG)
        logger_main = logging.getLogger('calc')
        logger_self.debug(f'logger_main type: {type(logger_main)}')
    except Exception as exc:
        logger_self.error(f'Error appeared during log initialization from dictionary: {exc}')
        logger_self.exception(f'Exception:')
        return None
    else:
        logger_self.debug(f'Log successfully initialized from dictionary')
        return logger_main

if __name__ == '__main__':
    pass
