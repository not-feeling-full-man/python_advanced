import logging.config

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s - %(levelname)s - %(message)s',
            'datefmt': '%H:%M:%S'
        },
        'detailed':{
            'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s - %(filename)s:%(lineno)d',
            'datefmt': '%H:%M:%S'

        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'standard',
            'level': 'DEBUG',
        },
        'file_handler': {
            'class': 'logging.handlers.RotatingFileHandler',
            'formatter': 'detailed',
            'filename': 'stderr.txt',
            'maxBytes': 1024 * 1024,  # 1MB
            'backupCount': 1,
            'level': 'DEBUG',
            'encoding': 'utf-8',
            'mode': 'a',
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

logging.config.dictConfig(LOGGING_CONFIG)
logger = logging.getLogger('main_app')