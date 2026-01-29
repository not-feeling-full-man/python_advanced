from pathlib import Path
import logging.handlers
import logging.config

class ASCIIFilter(logging.Filter):
    def __init__(self):
        super().__init__()

    def filter(self, record: logging.LogRecord) -> bool:
        if record.msg.isascii():
            return True
        else:
            message = str(record)

            with open(file='logs/bad_words.log', mode='a', encoding='utf-8') as bwf:
                bwf.write(message + '\n')
            return False

def check_create_folder_for_logs(file_name: str | Path):
    if isinstance(file_name, str):
        file_name = Path(file_name)
    if file_name.parent != '.':
        folder_name_for_logs: Path = file_name.parent.resolve()
        folder_name_for_logs.mkdir(parents=True, exist_ok=True)


def return_logger(logger_name: str, log_file_name: str) -> logging.Logger | None:
    check_create_folder_for_logs(file_name=log_file_name)

    logging_config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'standard': {
                'format': '{asctime:s} {levelname} {name} {module}.py {funcName}:{lineno} {message}',
                'style': '{',
            },
        },
        'filters': {
            'ascii_filter': {
                '()': ASCIIFilter,
            },
        },
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'formatter': 'standard',
                'level': 'DEBUG',
                'filters': ['ascii_filter'],
            },
            'main': {
                'class': 'logging.FileHandler',
                'formatter': 'standard',
                'filename': log_file_name,
                'level': 'DEBUG',
                'encoding': 'utf-8',
                'filters': ['ascii_filter'],
            },
            'utils': {
                'class': 'logging.FileHandler',
                'formatter': 'standard',
                'filename': log_file_name,
                'level': 'DEBUG',
                'encoding': 'utf-8',
                'filters': ['ascii_filter'],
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

    check_create_folder_for_logs(file_name=log_file_name)

    try:
        logging.config.dictConfig(logging_config)
        logger_return = logging.getLogger(logger_name)
    except Exception as exc:
        print(f'Error: {exc}')
        return None
    else:
        return logger_return


if __name__ == '__main__':
    self_log = return_logger(logger_name='self', log_file_name='self_logger.log')
    self_log.debug(f'Logger Debug Test')
    pass
