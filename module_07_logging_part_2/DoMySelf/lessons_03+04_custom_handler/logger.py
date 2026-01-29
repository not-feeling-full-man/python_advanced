import logging.config
import sys
import logger_customization
from logging import handlers

class CustomFileHandler(logging.Handler):
    def __init__(self, file_name, mode='a'):
        super().__init__()
        self.file_name = file_name
        self.mode = mode

    def emit(self, record: logging.LogRecord) -> None:
        message = self.format(record=record)
        with open(self.file_name, mode=self.mode) as file:
            file.write(f'{message}\n')




LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '{asctime:s} {levelname} {name} {module}.py {funcName}:{lineno} {message}',
            'style': '{',
        },
        'brief' : {
            'format': '%(asctime)s - %(levelname)s - %(name)s - %(message)s',
            'datefmt': '%H:%M:%S',
        },
        'brief_with_extra': {
            'format': '%(asctime)s - %(levelname)s - %(name)s - %(message)s - very: %(very)s',
            'datefmt': '%H:%M:%S',
        },
        'colored' : {
            'class': 'logger_customization.ColoredFormatter',
        },
        'jsonformat': {
            'class': 'logger_customization.JsonFormatter',
            'format': '{asctime:s} {levelname} {name} {module}.py {funcName}:{lineno} {message}',
            'style': '{',
        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'colored',
            'level': 'DEBUG',
        },
        'basic': {
            'class': 'logging.StreamHandler',
            'formatter': 'standard',
            'level': 'DEBUG',
        },
        'stderr': {
            'class': 'logging.StreamHandler',
            'stream': 'ext://sys.stderr',
            'formatter': 'brief',
            'level': 'DEBUG',
        },
        'my_stderr':{
            'class': 'logger_customization.MyHandler',
            'output_stream': sys.stderr,
            'formatter': 'brief',
            'level': 'DEBUG',
        },
        'file_handler': {
            'class': 'logging.handlers.RotatingFileHandler',
            'formatter': 'brief_with_extra',
            'filename': 'log_file.log',
            'maxBytes': 1024 * 1024 * 5,  # 5MB
            'backupCount': 3,
            'level': 'DEBUG',
            'encoding': 'utf-8',
            'mode': 'w',
        },
        'json_file_handler': {
            'class': 'logging.handlers.RotatingFileHandler',
            'formatter': 'jsonformat',
            'filename': 'log_file_json.log',
            'maxBytes': 1024 * 1024 * 5,  # 5MB
            'backupCount': 3,
            'level': 'DEBUG',
            'encoding': 'utf-8',
            'mode': 'w',
        },
        # in case custom handler or formatter at the same py file - use '()' and no quotation
        'just_file': {
            '()': CustomFileHandler,
            'level': 'DEBUG',
            'formatter': 'standard',
            'file_name': 'log_file_custom.log',
            'mode': 'a',
        },
    },
    'loggers': {
        'main_app': {
            'handlers': ['console', 'file_handler'],
            'level': 'DEBUG',
            'propagate': False,
        },
        'to_stderr': {
            'handlers': ['my_stderr'],
            'level': 'DEBUG',
            'propagate': False,
        },
        'to_json_file': {
            'handlers': ['basic', 'json_file_handler'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
    'root': {
        'handlers': ['console', 'file_handler'],
        'level': 'DEBUG',
    }
}


logging.config.dictConfig(LOGGING_CONFIG)
logger_standard = logging.getLogger('main_app')
logger_json = logging.getLogger('to_json_file')
logger_stderr = logging.getLogger('to_stderr')


logger_standard.info('Standard Info', extra={'very': 'much'})
logger_standard.warning('Standard Warning', extra={'very': 'much'})
logger_standard.error('Standard Error', extra={'very': 'much'})
logger_standard.debug('Standard Debug', extra={'very': 'much'})
logger_standard.critical('Standard Critical', extra={'very': 'much'})


logger_json.info('Json Info', extra={'very': 'much'})
logger_json.warning('Json Warning', extra={'very': 'much'})
logger_json.error('Json Error', extra={'very': 'much'})
logger_json.debug('Json Debug', extra={'very': 'much'})
logger_json.critical('Json Critical', extra={'very': 'much'})

logger_stderr.info('Stderr Info', extra={'very': 'much'})
logger_stderr.warning('Stderr Warning', extra={'very': 'much'})
logger_stderr.error('Stderr Error', extra={'very': 'much'})
logger_stderr.debug('Stderr Debug', extra={'very': 'much'})
logger_stderr.critical('Stderr Critical', extra={'very': 'much'})



