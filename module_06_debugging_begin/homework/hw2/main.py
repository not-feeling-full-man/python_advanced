"""
Задача 2. Сложность пароля
Что нужно сделать
К нам пришли сотрудники отдела безопасности и сказали, что, согласно новым стандартам безопасности, хорошим паролем
считается такой пароль, который не содержит в себе слов английского языка, так что нужно доработать программу
из предыдущей задачи.

Напишите функцию is_strong_password, которая принимает на вход пароль в виде строки, а возвращает булево значение,
которое показывает, является ли пароль хорошим по новым стандартам безопасности.

Советы и рекомендации
Список слов английского языка вы можете найти в файле /usr/share/dict/words. Берите слова длиной больше четырёх
символов. Скачайте файл, если у вас его нет.
Учтите, что функция может запускаться несколько раз, поэтому стоит сделать предобработку списка слов.
Подумайте, какая структура данных лучше всего подойдёт для того, чтобы быстро узнать, есть ли конкретное слово
в списке слов из файла.
Для извлечения всех слов из пароля воспользуйтесь регулярными выражениями.
Что оценивается
Игнорируется регистр слов: PaSsWoRd эквивалентно password.
Проверка на вхождение слова в файле работает не более чем за O(logN), где N — список слов английского языка.
О том, что такое «O большое», можно почитать в материалах Big O и «Сложность алгоритмов. Big O. Основы».

"""
from pathlib import Path
from typing import List
import getpass
import string
import re
import bisect

from logger import logger

WORDS_LIST: List[str] = []


def load_words_from_file(file_name: str) -> List[str]:
    logger.debug(f'Load words from file {file_name}')

    cwd = Path.cwd()
    file_path: Path = Path(cwd).joinpath(file_name)
    logger.debug(f'Full file name: {str(file_path)}')

    if not file_path.exists():
        logger.error(f'File {str(file_path)} not found. Could not load words list')
        return []

    return_list: List[str] = []

    with open(file=file_path, mode='r', encoding='utf-8') as file:
        zi: int = 0
        zis: int = 0
        for line in file:
            zi += 1
            if len(line) < 5:
                zis += 1
                continue
            return_list.append(line.strip().lower())

    logger.debug(
        f'Loaded {len(return_list)} words from file {file_name}. Total words: {zi}, skipped(len(words)<5): {zis}')

    return_list.sort()

    return return_list


def words_prepare():
    global WORDS_LIST

    words_list_file_name = 'words'
    WORDS_LIST = load_words_from_file(words_list_file_name)

    if len(WORDS_LIST) == 0:
        logger.error(f'Exit with error.')
        exit(1)


def print_menu() -> str:
    print(f'\n' * 2)

    print(f'Password requirements\n')
    print(f'\t- Password length >= 8')
    print(f'\t- Minimum one Upper letter')
    print(f'\t- Minimum one lower letter')
    print(f'\t- Minimum one digit')
    print(f'\t- Minimum one special symbol')
    print(f'\t- No spaces')
    print(f'\t- No words from dictionary')
    print(f'\t- Only latin letters')

    print(f'\nChoose action:')
    print(f'\t 1. Enter password to check')
    print(f'\t 2. Exit')
    z_choice: str = input('Enter your choice: ')
    return z_choice


def check_password(password: str) -> bool:
    """
    Password checker
        - length > 8
        - contains at least one digit
        - contains at least one lower case letter
        - contains at least one upper case letter
        - contains at least one special symbol
        - no spaces
        - only latin letters
        - no words from dictionary
    :param password:
    :return:
    """

    pattern = re.compile(r'[A-Za-z]{5,}')

    # Check password length >= 8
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
    # Get initial letters sequence(s)
    find_words: List[str] = pattern.findall(password)

    if len(find_words) > 0:
        logger.debug(f'Find characters sequence(s): {find_words}')

        for word in find_words:
            """
            Problem here in case the word in around other letters: zzzotherapplezzz
            we need to split text sequence to all possible combinations of letters > 4 and check them
            Do not know how to solve this with regular expressions
            """

            word_length: int = len(word)
            min_word_length: int = 5
            possible_words: List[str] = [word[i:j].lower()
                                            for i in range(word_length)
                                            for j in range(i + min_word_length, word_length + 1)]
            logger.debug(f'Possible words: {possible_words}')

            for possible_word in possible_words:
                word_index: int = bisect.bisect_left(WORDS_LIST, possible_word)
                logger.debug(f'Check possible word {possible_word} from sequence {word} index: {word_index}')

                if word_index < len(WORDS_LIST) and WORDS_LIST[word_index] == possible_word:
                    logger.debug(f'Found word in dictionary: {possible_word} index: {word_index}')
                    return False
        logger.debug(f'Characters sequence(s) was not found in dictionary')

    return True


def is_strong_password(password: str) -> bool:
    if not password:
        logger.warning('Password should not be empty')
        return False

    if not check_password(password):
        return False

    logger.debug(f'The password {password} is meets to all requirements')
    return True


def main():
    words_prepare()

    while True:
        z_choice: str = print_menu()
        if z_choice == '1':
            print()
            password = getpass.getpass('Enter your password: ')
            is_strong_password(password)
        elif z_choice == '2':
            break
        else:
            print(f'\nUnknown choice {z_choice}. Try again\n')


if __name__ == '__main__':
    logger.info('Start main')

    main()

    logger.info('Normal exit from main.')
