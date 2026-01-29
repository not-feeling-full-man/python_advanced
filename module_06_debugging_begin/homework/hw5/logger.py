import logging.config
import json

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '{"time":"%(asctime)s", "level":"%(levelname)s", "message":%(message)s}',
        },
        'screen': {
            'format': 'time:%(asctime)s, level:%(levelname)s, message:%(message)s',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'standard',
            'level': 'DEBUG',
        },
        'file_handler': {
            'class': 'logging.handlers.RotatingFileHandler',
            'formatter': 'standard',
            'filename': 'hw5.log',
            'maxBytes': 1024 * 1024 * 50,  # 50MB
            'backupCount': 50,
            'level': 'DEBUG',
            'encoding': 'utf-8',
            'mode': 'a',
        },
        'screen_only': {
            'class': 'logging.StreamHandler',
            'formatter': 'screen',
            'level': 'DEBUG',
        },
    },
    'loggers': {
        'main_app': {
            'handlers': ['console', 'file_handler'],
            'level': 'DEBUG',
            'propagate': False,
        },
        'console_log': {
            'handlers': ['screen_only'],
            'level': 'INFO',
            'propagate': False,
        },
    },
    'root': {
        'handlers': ['console', 'file_handler'],
        'level': 'DEBUG',
    }
}

class JsonAdapter(logging.LoggerAdapter):
    def process(self, msg, kwargs):
        z_msg = json.dumps(msg)
        return z_msg, kwargs


logging.config.dictConfig(LOGGING_CONFIG)
logger = JsonAdapter(logging.getLogger('main_app'))

c_logger = logging.getLogger('console_log')