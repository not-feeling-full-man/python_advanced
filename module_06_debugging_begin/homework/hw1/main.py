"""
Задача 1. Аутентификация
Что нужно сделать
Сконфигурируйте логгер программы из темы 4 так, чтобы он:

писал логи в файл stderr.txt;
не писал дату, но писал время в формате HH:MM:SS, где HH — часы, MM — минуты, SS — секунды с ведущими нулями. Например, 16:00:09;
выводил логи уровня INFO и выше.
Советы и рекомендации
 Уровни логов.

Что оценивается
Логи записываются в файл stderr.txt.
Время отображается с ведущими нулями.
"""

# !!!!!!!!!!!!!!!!
# Didn't get files for Homework from GitLab.
# Do not understand "Сконфигурируйте логгер программы из темы 4 так" - which part of code is it?
# According task name - Аутентификация, will use password generator

import string
import getpass
import hashlib

from logger import logger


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
    # Check password lenght >= 8
    if len(password) < 8:
        logger.warning('Password is too short')
        return False

    # At least one digit check
    if not any(char.isdigit() for char in password):
        logger.warning('Password does not contain digit')
        return False

    # At least one lower case letter check
    if not any(char.islower() for char in password):
        logger.warning('Password does not contain lower case letter')
        return False

    # At least one upper case letter check
    if not any(char.isupper() for char in password):
        logger.warning('Password does not contain upper case letter')
        return False

    # At least one special symbol check
    if not any(symbol in string.punctuation for symbol in password):
        logger.warning('Password does not contain special symbol')
        return False

    # Only latin letters check and no spaces
    for char in password:
        if not ord(char) in range(33, 127):
            logger.warning('Password contains invalid symbol')
            return False

    return True


def input_and_check_password() -> bool:
    password = getpass.getpass('Enter your password: ')

    if not password:
        logger.warning('Password should not be empty')
        return False

    if not check_password(password):
        logger.debug(f'Invalid password: {password}')
        return False

    try:
        hasher = hashlib.md5()
        logger.debug(f'Password: {hasher}')

        hasher.update(password.encode('latin-1'))
        logger.debug(f'Hashed password: {hasher.hexdigest()}')


    except ValueError as exc:
        logger.exception(f'Invalid symbol in password', exc_info=exc)
    except Exception as exc:
        logger.exception(f'Unspecified error', exc_info=exc)
    else:
        if hasher.hexdigest() == '2af5fba29bf48a8d4917e7f49196d15a':
            logger.info('Password is correct')
            return True

    return False


if __name__ == '__main__':

    logger.info('Start program')

    count_number: int = 3

    logger.info(f'You have {count_number} attempts to enter password')

    while count_number > 0:
        if input_and_check_password():
            logger.debug(f'Entered correct password. Attempts left: {count_number}')
            exit(0)
        count_number -= 1

    logger.error('You have entered wrong password 3 times')
    logger.info('Exit program with error code 1')
    exit(1)



