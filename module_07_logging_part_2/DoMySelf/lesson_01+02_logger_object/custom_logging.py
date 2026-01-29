import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s || %(name)s || %(levelname)s || %(message)s || %(module)s.%(funcName)s:%(lineno)d'
)

root_logger = logging.getLogger()



sub_1_logger = logging.getLogger('root_logger.sub_1_logger')
sub_2_logger = logging.getLogger('root_logger.sub_2_logger')
sub_sub_1_logger = logging.getLogger('root_logger.sub_2_logger.sub_sub_2_logger')
sub_1_logger.setLevel('DEBUG')
sub_sub_1_logger.setLevel('DEBUG')



def main():
    root_logger.info(f'Root Logger. Info message')

    sub_1_logger.info(f'Sub_1 Logger. Info message')
    sub_2_logger.info(f'Sub_2 Logger. Info message')
    sub_sub_1_logger.info(f'Sub_Sub_1 Logger. Info message')




if __name__ == '__main__':
    main()