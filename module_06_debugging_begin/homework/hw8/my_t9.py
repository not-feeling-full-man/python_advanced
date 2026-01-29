"""
У нас есть кнопочный телефон (например, знаменитая Nokia 3310), и мы хотим,
чтобы пользователь мог проще отправлять СМС. Реализуем своего собственного клавиатурного помощника.

Каждой цифре телефона соответствует набор букв:
* 2 — a, b, c;
* 3 — d, e, f;
* 4 — g, h, i;
* 5 — j, k, l;
* 6 — m, n, o;
* 7 — p, q, r, s;
* 8 — t, u, v;
* 9 — w, x, y, z.

Пользователь нажимает на клавиши, например 22736368, после чего на экране печатается basement.

Напишите функцию my_t9, которая принимает на вход строку, состоящую из цифр 2–9,
и возвращает список слов английского языка, которые можно получить из этой последовательности цифр.
"""

from random import randint
from pathlib import Path
from typing import List, Dict, Any, Optional


from logger import logger

T9_INT_CHAR_DICT: Dict[int, list] = {2: ['a', 'b', 'c'],
                                    3: ['d', 'e', 'f'],
                                    4: ['g', 'h', 'i'],
                                    5: ['j', 'k', 'l'],
                                    6: ['m', 'n', 'o'],
                                    7: ['p', 'q', 'r', 's'],
                                    8: ['t', 'u', 'v'],
                                    9: ['w', 'x', 'y', 'z']}

T9_CHAR_INT_DICT: Dict[str, str] = {'a': '2','b': '2','c': '2',
                                    'd': '3','e': '3','f': '3',
                                    'g': '4','h': '4','i': '4',
                                    'j': '5','k': '5','l': '5',
                                    'm': '6','n': '6','o': '6',
                                    'p': '7','q': '7','r': '7', 's': '7',
                                    't': '8','u': '8','v': '8',
                                    'w': '9','x': '9','y': '9', 'z': '9'}


class DictWords:

    def __init__(self, dictionary_file: Path):
        self.path_to_dict_file: Path = dictionary_file
        self.words_dict: Dict[str, List[str]] = {}
        self.words_t9_code: List[str] = []
        self.raw_words_data: str = ''
        self.words_for_test: List[str] = []
        

    @staticmethod
    def convert_word_to_digits(inp_word: str) -> bool | str:
        """ Convert word from chars to numbers according T9 principals """

        z_code: str = ''
        try:
            for char in inp_word:
                z_code = z_code + T9_CHAR_INT_DICT[char]
        except KeyError as exc:
            logger.error(f'Can`t convert word {inp_word}. Skip word. Error: {exc}')
            return False
        except Exception as exc:
            logger.error(f'Unspecified error for word {inp_word} converting. Skip word. Error: {exc}')
            return False
        else:
            #logger.debug(f'Word: {inp_word}, converted to z_code: {z_code}')
            return z_code


    def load_dictionary_from_file(self) -> bool:
        """ Load words list from file"""
        try:
            with open(self.path_to_dict_file, 'r', encoding='utf-8') as f:
                z_data:str = f.read()
                logger.debug(f'data type {type(z_data)}')
        except OSError as exc:
            logger.error(f'OS Error while dictionary file opening: {exc}')
            return False
        except Exception as exc:
            logger.error(f'Unspecified error while dictionary file opening: {exc}')
            return False
        else:
            logger.debug(f'Dictionary file loaded')
            self.raw_words_data = z_data
            return True

    def process_raw_dict(self):
        """ Process list of words -> prepare self.words dictionary
                        {'WordAsT9Numbers' : [List of words coded by this number]
        """
        # error raw data loading
        if not self.load_dictionary_from_file():
            logger.error(f'Raw data not loaded. Exit.')
            exit('Error dictionary loading from file')

        # process line by line
        for line in self.raw_words_data.split('\n'):
            #cleeanup line
            line = line.strip().lower()
            if line.endswith("'s"):
                line = line[:-2]

            # convert to T9 numbers
            z_conv_word = self.convert_word_to_digits(line)


            if z_conv_word and len(z_conv_word) > 1:
                if z_conv_word in self.words_dict:
                    # if allready in dictionary -> append word to list
                    if line not in self.words_dict[z_conv_word]:
                        self.words_dict[z_conv_word].append(line)
                        logger.debug(f'Updated item in words dictionary {z_conv_word}: {self.words_dict[z_conv_word]}')
                else:
                    # if new number in dictionary -> create record
                    self.words_dict[z_conv_word] = [line]
                    logger.debug(f'New item in words dictionary {z_conv_word}: {self.words_dict[z_conv_word]}')

            else:
                continue


        logger.debug(f'{len(self.words_dict)} words added to t9 dictionary')



    def my_t9(self, input_numbers: str) -> List[str] | bool:
        """
        Return words list corresponding to input_numbers T9 code
        """
        if not input_numbers:
            return False
        z_list = self.words_dict[input_numbers]
        return z_list



if __name__ == '__main__':

    t9_dictionary = DictWords(dictionary_file=Path('words'))
    t9_dictionary.load_dictionary_from_file()
    t9_dictionary.process_raw_dict()

    t9_codes_list = ['5464637', '34727633', '483329', '78625465337', '73235878464',
                     '244269', '76637', '2425387', '948', '2225754337']

    for code in t9_codes_list:
        if t9_dictionary.my_t9(input_numbers=code):
            logger.info(f'For code {code} words: {t9_dictionary.my_t9(code)}')
        else:
            logger.info(f'Word(s) not found for code {code}')


    # numbers: str = input()
    # words: List[str] = my_t9(numbers)
    # print(*words, sep='\n')
