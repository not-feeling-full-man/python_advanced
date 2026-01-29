
from typing import Union, Callable
from operator import sub, mul, truediv, add
from logger.logger import return_logger

if return_logger():
    logger_utils = return_logger()
else:
    exit('Can`t initialize logger. Exit')

OPERATORS = {
    '+': add,
    '-': sub,
    '*': mul,
    '/': truediv,
}

Numeric = Union[int, float]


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
