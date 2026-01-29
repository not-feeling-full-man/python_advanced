import time
from utils import string_to_operator
from logger.logger import return_logger

logger_main = return_logger(logger_name='main', log_file_name='logs/main.log')

if not logger_main:
    exit('Can`t initialize logger. Exit')

def calc(args):
    logger_main.info(f'Arguments: {args}')
    #print("Arguments: ", args)

    num_1 = args[0]
    operator = args[1]
    num_2 = args[2]

    try:
        num_1 = float(num_1)
    except ValueError as e:
        logger_main.error(f'Error while converting number 1: {e}')
        # print("Error while converting number 1")
        # print(e)
        return

    try:
        num_2 = float(num_2)
    except ValueError as e:
        logger_main.error(f'Error while converting number 2: {e}')
        # print("Error while converting number 2")
        # print(e)
        return
    if not string_to_operator(operator):
        logger_main.warning(f'Can`t calculate - problem with operator.')
        return

    operator_func = string_to_operator(operator)

    result = operator_func(num_1, num_2)

    logger_main.info(f'Result: {result}')
    #print("Result: ", result)

    logger_main.info(f'{num_1} {operator} {num_2} = {result}')
    #print(f'{num_1} {operator} {num_2} = {result}')

if __name__ == '__main__':
    # calc(sys.argv[1:])
    logger_main.info(f'Start main')

    calc('2+3')
    calc('a+3')
    calc('3c3')
    time.sleep(1)

    calc('5+3')
    calc('3/a')
    calc('2c2')
    time.sleep(1)

    calc('1+1')
    calc('b+3')
    calc('5a3')
    time.sleep(1)
    logger_main.info(f'____End main_____')
    logger_main.critical(f'Module Main Test CRITICAL message')
    logger_main.error(f'Module Main Test ERROR message')
    logger_main.warning(f'Module Main Test WARNING message')
    logger_main.info(f'Module Main Test INFO message')
    logger_main.debug(f'Module Main Test DEBUG message')

    logger_main.critical(f'Module Main Test CRITICAL message with non ASCII symbols - ÎŒØ∏‡°⁄·°€йцукен')
    logger_main.error(f'Module Main Test ERROR message with non ASCII symbols - ÎŒØ∏‡°⁄·°€йцукен')
    logger_main.warning(f'Module Main Test WARNING message with non ASCII symbols - ÎŒØ∏‡°⁄·°€йцукен')
    logger_main.info(f'Module Main Test INFO message with non ASCII symbols - ÎŒØ∏‡°⁄·°€йцукен')
    logger_main.debug(f'Module Main Test DEBUG message with non ASCII symbols - ÎŒØ∏‡°⁄·°€йцукен')

