import time
import multiprocessing

from logger.logger import log_initialization

def flask_server():
    import server

def log_generator_process(logger_name: str):
    """
        Generate log records every 5 seconds
        After 3 min - stop
    """

    print(f'Logger name: {logger_name}')
    log_file_path: str = f'logs/{logger_name}.log'
    print(f'Log file path: {log_file_path}')

    logger = log_initialization(logger_name=logger_name, log_file_name=log_file_path)
    message_no: int = 1
    while True:
        logger.debug(f'Debug message. Logger: {logger_name}. Message number: {message_no}')
        logger.info(f'Info message. Logger: {logger_name}. Message number: {message_no}')
        logger.warning(f'Warning message. Logger: {logger_name}. Message number: {message_no}')
        logger.error(f'Error message. Logger: {logger_name}. Message number: {message_no}')
        logger.critical(f'Critical message. Logger: {logger_name}. Message number: {message_no}')
        time.sleep(5)
        message_no += 1
        if message_no >= 60:  # 3 minutes (300 seconds) / 5 seconds = 60 iterations
            break


    log_gen_main(logger_name)


def main():
    server_process = multiprocessing.Process(target=flask_server)

    log_name_1: tuple = ('log_generator_1',)
    print(f'Log name 1: {log_name_1}')
    log_name_2: tuple = ('log_generator_2',)

    log_generator_process_1 = multiprocessing.Process(target=log_generator_process, args=log_name_1)
    log_generator_process_2 = multiprocessing.Process(target=log_generator_process, args=log_name_2)


    server_process.start()
    time.sleep(3) # Give the server some time to start

    log_generator_process_1.start()
    time.sleep(1) # split log generators in time. Do not know how to make flask server handle multiple requests at the same time
    log_generator_process_2.start()

    log_generator_process_1.join()
    log_generator_process_2.join()
    server_process.join()

if __name__ == '__main__':
    main()
