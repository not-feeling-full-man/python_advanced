import json
from logging import Formatter
from typing import Dict, Any
from pathlib import Path
import logging.handlers
import logging.config


class CustomHTTPHandler(logging.handlers.HTTPHandler):

    def mapLogRecord(self, record: logging.LogRecord) -> str | Dict[str, Any]:
        """
        Convert a LogRecord to a dictionary suitable for sending to the server.
        :param record: log record
        :return: prepared dictionary

        for studding purposes parameter return_as_json. If True - return JSON string, else - return dict

        """
        #log_dict_record: Dict[str, Any] = record.__dict__
        return_as_json: bool = False


        zlog_record_dict: dict = {
            'asctime': self.formatter.formatTime(record=record, datefmt=self.formatter.datefmt),
            'level_name': record.levelname,
            'logger_name': record.name,
            'module': record.module,
            'funcname': record.funcName,
            'lineno': record.lineno,
            'message': record.getMessage(),
            }

        if return_as_json:
            json_record: str = json.dumps(zlog_record_dict)
            return json_record
        else:
            return zlog_record_dict



def check_create_folder_for_logs(file_name: str | Path):
    if isinstance(file_name, str):
        file_name = Path(file_name)
    if file_name.parent != '.':
        folder_name_for_logs: Path = file_name.parent.resolve()
        folder_name_for_logs.mkdir(parents=True, exist_ok=True)

def log_initialization(logger_name: str, log_file_name: str | Path = None) -> logging.Logger:
    log_file_name: str = log_file_name
    check_create_folder_for_logs(file_name=log_file_name)

    logging_config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
                'standard': {
                    'format': '{asctime:s} {levelname} {name} {module}.py {funcName}:{lineno} {message}',
                    'style': '{',
                    'datefmt': '%Y-%m-%d %H:%M:%S',
                },
            },
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'stream': 'ext://sys.stdout',
                'formatter': 'standard',
                'level': 'DEBUG',
            },
            'file':{
                    'class': 'logging.handlers.RotatingFileHandler',
                    'formatter': 'standard',
                    'filename': 'logs/log_generator.log',
                    'maxBytes': 1024 * 1024 * 5,  # 5MB
                    'backupCount': 3,
                    'level': 'DEBUG',
                    'encoding': 'utf-8',
                },
            'http': {
                'class': CustomHTTPHandler,  # 'logging.handlers.HTTPHandler'
                'host': '127.0.0.1:5000',
                'url': '/log',
                'method': 'POST',
                'secure': False,
                'formatter': 'standard',
            }
        },
        'loggers': {
            logger_name: {
                'handlers': ['console', 'file', 'http'],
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
    return_logger = logging.getLogger(logger_name)
    return return_logger

def main():
    pass

if __name__ == '__main__':
    main()