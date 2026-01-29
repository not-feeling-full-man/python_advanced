"""
Custom logger configuration based on parameters
    logger_name,
    log_level,
    console,
    colored_console,
    save_to_file,
    file_name for log file
    file_save_handler,
    to_json,
    fields_in_order for log record
"""

from typing import Literal, List, Optional, Dict, Any
import json
import logging.handlers
import logging.config

from pathlib import Path


class CustomFormatter(logging.Formatter):
    """
    Custom formatter - change color for messages depending on message level
    Mostly useful for console view of the logs.
    see colors for ANSI - https://en.wikipedia.org/wiki/ANSI_escape_code
    """
    __colors = {
        'grey': '\x1b[36m',
        'blue': '\x1b[34m',
        'yellow': '\x1b[33m',
        'red': '\x1b[31m',
        'bold_red': '\x1b[31;1m',
        'reset': '\x1b[0m',  # to "close" change the color command
    }
    # decoder for fields to logging format
    __fields = {
        'timestamp': '%(asctime)s',
        'level': '%(levelname)s',
        'modulename': '%(module)s',
        'filename': '%(filename)s',
        'functname': '%(funcName)s',
        'lineno': '%(lineno)d',
        'logger': '%(name)s',
        'message': '%(message)s',
    }

    def __init__(self,
                 fields_list_in_order: List[str],
                 colored: bool = False,
                 to_json: bool = False):
        super().__init__()
        self.__fields_list_in_order: List[str] = fields_list_in_order
        self.__colored = colored
        self.__to_json = to_json
        self.__detailed_json = False  # hardcoded in case we need ALL fields from log message in json

    def __prepare_fmt_record(self, record: logging.LogRecord) -> str:
        """
        Combine log message from list of fields and add ANSI esc code for appropriate color
                            depending on message level and if self.colored=True
        :param record: logger message
        :return: log record as str
        """

        fmt: str = ''
        # generate log message based on fields list
        for field in self.__fields_list_in_order:
            fmt = fmt + self.__fields[field] + ' '

        if self.__colored:
            #Prepare colored message if required
            zformats = {
                logging.DEBUG: self.__colors['grey'] + fmt.strip() + self.__colors['reset'],
                logging.INFO: self.__colors['blue'] + fmt.strip() + self.__colors['reset'],
                logging.WARNING: self.__colors['yellow'] + fmt.strip() + self.__colors['reset'],
                logging.ERROR: self.__colors['red'] + fmt.strip() + self.__colors['reset'],
                logging.CRITICAL: self.__colors['bold_red'] + fmt.strip() + self.__colors['reset'],
            }
            log_fmt = zformats.get(record.levelno)
        else:
            log_fmt = fmt

        return log_fmt


    def __prepare_json_record(self, record: logging.LogRecord) -> Dict[str, Any]:
        """
        Prepare log message as a JSON. Only if to_json==True and colored == False
        :param record: logger message
        :return: str
        """
        json_template = {
            'timestamp': self.formatTime(record=record, datefmt=self.datefmt),
            'level': record.levelname,
            'modulename': record.module,
            'filename': record.filename,
            'functname': record.funcName,
            'lineno': record.lineno,
            'logger': record.name,
            'message': record.getMessage(),
        }

        # prepare json record based on fields list
        json_record: Dict[str, str] = dict()
        for field in self.__fields_list_in_order:
            json_record[field] = json_template[field]

        # if record has additional fields - add them to json record
        if record.exc_info:
            json_record['exc_info'] = self.formatException(record.exc_info)

        # if detailed json required - add all other fields from log record
        if self.__detailed_json:
            for key, value in record.__dict__.items():
                if key not in json_record and key not in logging.LogRecord.__dict__:
                    json_record[key] = value

        return json_record

    def format(self, record: logging.LogRecord):
        """
        Replace default formatter to a new one according parameters
        JSON couldn`t be colored

        :param record: record from logger
        :return: formatter for logger
        """
        if self.__to_json:
            json_record = self.__prepare_json_record(record=record)
            return json.dumps(json_record)
        else:
            log_fmt = self.__prepare_fmt_record(record=record)
            formatter = logging.Formatter(log_fmt)
            return formatter.format(record=record)



def logger_initialize(
        logger_name: str = 'main',
        log_level: str = Literal['CRITICAL', 'ERROR', 'WARNING', 'INFO', 'DEBUG'],
        console: bool = True,
        colored_console: bool = False,
        save_to_file: bool = False,
        file_name: Path | str = 'logfile.log',
        file_save_handler: str = Literal['File', 'RotatingFileHandler', 'TimedRotatingFileHandler'],
        to_json: bool = False,
        fields_in_order: Optional[List[str]] = None
) -> logging.Logger | None:
    """
    Prepare and configure logger according input parameters
    :param logger_name: Logger name. main by default
    :param log_level: Log level to use. Possible values: 'CRITICAL', 'ERROR', 'WARNING', 'INFO', 'DEBUG'
    :param console: Show log in console True/False
    :param colored_console: Show log in console in colored mode True/False. Will be overridden by parameter to_json=True
    :param save_to_file: Save to file or not True/False
    :param file_name: Set file name for log file. Default logfile.log
    :param file_save_handler: What handler to use for file save
                Possible values: 'File', 'RotatingFileHandler', 'TimedRotatingFileHandler'
    :param to_json: All messages in json format. Couldn`t be colored. Override parameter colored_console
    :param fields_in_order: fields to display in log message in output order
    :return: configured logger
    """

    #check and create folder for logs if applicable i.e. folder name provided in file name logs/log.log
    if save_to_file:
        check_create_folder_for_logs(file_name=file_name)

    # Define base dictionary to configure logger
    logging_config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
        },
        'handlers': {
        },
        'loggers': {
        },
    }

    handlers_list:List[str] = []

    fields_list = ['timestamp', 'level', 'modulename', 'filename', 'functname', 'lineno', 'logger', 'message']

    if not fields_in_order:
        # if no fields for message was provided, assign default
        fields_in_order = ['timestamp', 'level', 'logger', 'message']
    elif not all(item in fields_list for item in fields_in_order):
        # if wrong fields for message was provided
        return None

    # if log not to console and not to file - just dummy logger initialization
    if not console and not save_to_file:
        return None

    #formatter and handler for console
    if console:
        logging_config['formatters']['console_formatter'] =   \
                        {'()': CustomFormatter,
                        'fields_list_in_order': fields_in_order,
                        'colored': colored_console,
                        'to_json': to_json,
                        }

        logging_config['handlers']['console'] = {
                                    'class': 'logging.StreamHandler',
                                    'stream': 'ext://sys.stdout',
                                    'formatter': 'console_formatter',
                                                }
        handlers_list.append('console')

    if save_to_file:
        #formatter for file logging
        logging_config['formatters']['file_formatter'] = {
                        '()': CustomFormatter,
                         'fields_list_in_order': fields_in_order,
                         'colored': False,
                         'to_json': to_json
                         }
        # 3 options for file logging
        if file_save_handler == 'File':
            logging_config['handlers']['file'] = {
                'class': 'logging.FileHandler',
                'formatter': 'file_formatter',
                'filename': file_name,
                'encoding': 'utf-8',
                'level': log_level,
                }
        elif file_save_handler == 'RotatingFileHandler':
            logging_config['handlers']['file'] = {
                'class': 'logging.handlers.RotatingFileHandler',
                'formatter': 'file_formatter',
                'filename': file_name,
                'maxBytes': 1024 * 1024 * 5,  # 5MB
                'backupCount': 3,
                'encoding': 'utf-8',
            }
        elif file_save_handler == 'TimedRotatingFileHandler':
            logging_config['handlers']['file'] = {
                'class': 'logging.handlers.RotatingFileHandler',
                'formatter': 'file_formatter',
                'filename': file_name,
                'when': 'midnight',
                'interval': 1,
                'backupCount': 3,
                'encoding': 'utf-8',
            }

        handlers_list.append('file')



    # configure logger
    logging_config['loggers'] = {
                logger_name: {
                    'handlers': handlers_list,
                    'level': log_level,
                    'propagate': False,
                },
        }

    logging.config.dictConfig(logging_config)
    logger = logging.getLogger(logger_name)

    return logger

def check_create_folder_for_logs(file_name: str | Path):
    if isinstance(file_name, str):
        file_name = Path(file_name)
    if file_name.parent != '.':
        folder_name_for_logs: Path = file_name.parent.resolve()
        folder_name_for_logs.mkdir(parents=True, exist_ok=True)

if __name__ == '__main__':
    log_file = 'logger_self.log'
else:
    log_file = 'logger/logger_self.log'

logger_self = logger_initialize(
    logger_name='logger_self',
    log_level='DEBUG',
    console=True,
    colored_console=True,
    save_to_file=True,
    file_name=log_file,
    file_save_handler='File',
    to_json=True,
    fields_in_order=['timestamp', 'level', 'logger', 'functname', 'lineno', 'message']
)
if logger_self:
    logger_self.debug(f'Test DEBUG')
    logger_self.info(f'Test INFO')
    logger_self.warning(f'Test WARNING')
    logger_self.error(f'Test ERROR')
    logger_self.critical(f'Test CRITICAL')

