
from typing import Union, Callable
from operator import sub, mul, truediv, add
from logger.logger import logger_initialize

logger_utils = logger_initialize(
    logger_name='logger_utils',
    log_level='DEBUG',
    console=True,
    colored_console=False,
    save_to_file=True,
    file_name='logs/logger_utils.log',
    file_save_handler='RotatingFileHandler',
    to_json=True,
    fields_in_order=['timestamp', 'level', 'logger', 'functname', 'lineno', 'message']
)
if not logger_utils:
    exit('Can`t initialize logger. Exit')

OPERATORS = {
    '+': add,
    '-': sub,
    '*': mul,
    '/': truediv,
}

Numeric = Union[int, float]

logger_utils.debug(f'Utils module Test DEBUG')
logger_utils.info(f'Utils module Test INFO')
logger_utils.warning(f'Utils module Test WARNING')
logger_utils.error(f'Utils module Test ERROR')
logger_utils.critical(f'Utils module Test CRITICAL')



def string_to_operator(value: str) -> Callable[[Numeric, Numeric], Numeric] | bool:
    """
    Convert string to arithmetic function
    :param value: basic arithmetic function
    """
    if not isinstance(value, str):
        logger_utils.error(f'wrong operator type: {value}')
        #print("wrong operator type", value)
        #raise ValueError("wrong operator type")
        return False


    if value not in OPERATORS:
        logger_utils.error(f'wrong operator value: {value}')
        #print("wrong operator value", value)
        #raise ValueError("wrong operator value")
        return False

    return OPERATORS[value]

if __name__ == '__main__':
    pass
