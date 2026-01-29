import logging.config

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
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
            'filename': 'binary_tree.log',
            'maxBytes': 1024 * 1024 * 2,  # 2MB
            'backupCount': 2,
            'level': 'DEBUG',
            'encoding': 'utf-8',
            'mode': 'a',
        },
    },
    'loggers': {
        'main_app': {
            'handlers': ['console', 'file_handler'],
            'level': 'INFO',
            'propagate': False,
        },
    },
    'root': {
        'handlers': ['console', 'file_handler'],
        'level': 'INFO',
    }
}

logging.config.dictConfig(LOGGING_CONFIG)
c_logger = logging.getLogger('main_app')