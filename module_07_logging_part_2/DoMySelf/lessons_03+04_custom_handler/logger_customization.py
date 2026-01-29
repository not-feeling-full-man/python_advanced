import logging
import json
import sys

class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord):
        json_record = {
            'timestamp': self.formatTime(record=record, datefmt=self.datefmt),
            'level': record.levelname,
            'modulename': record.module,
            'functname': record.funcName,
            'lineno': record.lineno,
            'logger': record.name,
            'message': record.getMessage(),
        }
        if record.exc_info:
            json_record['exc_info'] = self.formatException(record.exc_info)

        for key, value in record.__dict__.items():
            if key not in json_record and key not in logging.LogRecord.__dict__:
                json_record[key] = value

        return json.dumps(json_record)

class ColoredFormatter(logging.Formatter):

    grey = '\x1b[36m'
    blue = '\x1b[34m'
    yellow = '\x1b[33m'
    red = '\x1b[31m'
    red_background = '\x1b[31;1m'
    reset = '\x1b[0m' # to "close" change the color command

    fmt = ('%(asctime)s %(levelname)s Logger: %(name)s FileName: %(filename)s, Module: %(module)s,'
           ' FuncName: %(funcName)s, LineNo: %(lineno)s Message: %(message)s')

    FORMATS = {
        logging.DEBUG : grey + fmt + reset,
        logging.INFO: blue + fmt + reset,
        logging.WARNING: yellow + fmt + reset,
        logging.ERROR: red + fmt + reset,
        logging.CRITICAL: red_background + fmt + reset,
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)


class MyHandler(logging.Handler):

    def __init__(self, output_stream: str = sys.stderr):
        super().__init__()
        print(f'__init__: {output_stream}')
        self.output_stream = sys.stdout if output_stream == sys.stdout else sys.stderr
        print(f'Self: {self}')

    def emit(self, record: logging.LogRecord) -> None:
        message = self.format(record=record)
        print(message, file=self.output_stream)