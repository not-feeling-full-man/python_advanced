import json
import logging.config

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '{"time":"%(asctime)s", "level":"%(levelname)s", "message":%(message)s}',
            'datefmt': '%H:%M:%S',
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
            'filename': 'skillbox_json_messages.log',
            'level': 'DEBUG',
            'mode': 'w',
        },
    },
    'loggers': {
        'main_app': {
            'handlers': ['console', 'file_handler'],
            'level': 'DEBUG',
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