import getpass
import hashlib
import logging
import string

logger = logging.getLogger('password_checker')


def check_password(password: str) -> bool:
    """
    Password checker
        - lenght > 8
        - contains at least one digit
        - contains at least one lower case letter
        - contains at least one upper case letter
        - contains at least one special symbol
        - no spaces
        - only latin letters
    :param password:
    :return:
    """
    if len(password) < 8:
        logger.warning('Password is too short')
        return False

    if not any(char.isdigit() for char in password):
        logger.warning('Password does not contain digit')
        return False

    if not any(char.islower() for char in password):
        logger.warning('Password does not contain lower case letter')
        return False

    if not any(char.isupper() for char in password):
        logger.warning('Password does not contain upper case letter')
        return False

    if not any(symbol in string.punctuation for symbol in password):
        logger.warning('Password does not contain special symbol')
        return False

    for char in password:
        if not ord(char) in range(33, 127):
            logger.warning('Password contains invalid symbol')
            return False

    return True


def input_and_check_password():
    password = getpass.getpass('Enter your password: ')

    if not password:
        logger.warning('Password is empty')
        return False
    if not check_password(password):
        logger.debug(f'Invalid password: {password}')
        return False

    try:
        hasher = hashlib.md5()
        logger.debug(f'Password: {hasher}')

        hasher.update(password.encode('latin-1'))
        logger.debug(f'Hashed password: {hasher.hexdigest()}')

        if hasher.hexdigest() == '2af5fba29bf48a8d4917e7f49196d15a':
            logger.info('Password is correct')
            return True

    except ValueError as exc:
        logger.exception(f'Invalid symbol in password', exc_info=exc)

    return False


if __name__ == '__main__':
    logging.basicConfig(level=logging.DEBUG)
    logger.info('Enter password')
    count_number: int = 3
    logger.info(f'You have {count_number} attempts to enter password')
    while count_number > 0:
        if input_and_check_password():
            exit(0)
        count_number -= 1

    logger.error('You have entered wrong password 3 times')
    exit(1)
