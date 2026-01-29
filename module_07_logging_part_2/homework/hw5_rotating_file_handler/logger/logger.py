import logging.handlers
import logging.config



LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard' : {
            'format': '{asctime:s} {levelname} {name} {module}.py {funcName}:{lineno} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'standard',
            'level': 'DEBUG',
        },
        'main': {
            'class': 'logging.FileHandler',
            'formatter': 'standard',
            'filename': 'logs/main.log',
            'level': 'DEBUG',
            'encoding': 'utf-8',
        },
        'utils': {
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'formatter': 'standard',
            'filename': 'logs/utils.log',
            'level': 'INFO',
            'when': 'S',
            'interval': 10,
            'backupCount': 1,
            'encoding': 'utf-8',
        },
    },
    'loggers': {
        'main': {
            'handlers': ['console', 'main'],
            'level': 'DEBUG',
            'propagate': False,
        },
        'utils': {
            'handlers': ['console', 'utils'],
            'level': 'INFO',
            'propagate': False,
        },
        'self': {
            'handlers': ['console'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}


def return_logger(logger_name: str) -> logging.Logger | None:
    try:
        logging.config.dictConfig(LOGGING_CONFIG)
        logger_return = logging.getLogger(logger_name)
    except Exception as exc:
        print(f'Error: {exc}')
        return None
    else:
        return logger_return

if __name__ == '__main__':
    self_log = return_logger('self')
    self_log.debug(f'Logger Debug Test')
    pass
