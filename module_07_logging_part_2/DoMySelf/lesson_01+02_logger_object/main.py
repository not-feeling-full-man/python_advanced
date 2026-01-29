import logging

root_logger = logging.getLogger()
# without this - no messages in child loggers
logging.basicConfig()

module_logger = logging.getLogger('module_logger')
module_logger.setLevel('INFO')
module_logger.propagate = False

submodule_logger = logging.getLogger('module_logger.submodule_logger')
submodule_logger.setLevel('DEBUG')
submodule_logger.propagate=True


custom_handler = logging.StreamHandler()
module_logger.addHandler(custom_handler)
formatter = logging.Formatter(fmt='%(levelname)s | %(name)s | %(message)s')
custom_handler.setFormatter(formatter)
file_handler = logging.FileHandler('applog.log', mode='w')
file_handler.setFormatter(formatter)
module_logger.addHandler(file_handler)




def main():
    print(f'\nRoot logger')
    print(root_logger)
    print(root_logger.handlers)

    print(f'\nMain logger')
    print(module_logger)
    print(module_logger.handlers)


    print(f'\nUtils logger')
    print(submodule_logger)
    print(submodule_logger.handlers)

    module_logger.info(f'Main Logger message')
    submodule_logger.debug(f'Submodule Logger message')

if __name__ == '__main__':
    main()
