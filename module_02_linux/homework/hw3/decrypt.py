"""
Вася решил передать Пете шифрограмму.
Поскольку о промышленных шифрах Вася ничего не знает,
он решил зашифровать сообщение следующим образом: он посылает Пете строку.

Каждый символ строки — либо буква, либо пробел, либо точка «.», либо две точки «..».
Если после какой-то буквы стоит точка, значит, мы оставляем букву без изменений
(об одной точке Вася задумался, чтобы усложнить расшифровку). Саму точку при этом надо удалить.
Если после какой-то буквы стоят две точки, то предыдущий символ надо стереть. Обе точки при этом тоже нужно удалить.
Возможна ситуация, когда сообщение после расшифровки будет пустым.
В качестве результата можно вернуть просто пустую строку.

Примеры шифровок-расшифровок:

абра-кадабра. → абра-кадабра
абраа..-кадабра → абра-кадабра
абраа..-.кадабра → абра-кадабра
абра--..кадабра → абра-кадабра
абрау...-кадабра → абра-кадабра (сначала срабатывает правило двух точек, потом правило одной точки)
абра........ → <пустая строка>
абр......a. → a
1..2.3 → 23
. → <пустая строка>
1....................... → <пустая строка>

Помогите Пете написать программу для расшифровки.
Напишите функцию decrypt, которая принимает на вход шифр в виде строки, а возвращает расшифрованное сообщение.

Программа должна работать через конвейер (pipe):

$ echo  ‘абраа..-.кадабра’ | python3 decrypt.py
абра-кадабра

Команда echo выводит текст (в стандартный поток вывода).
"""

import sys
from typing import Optional, Callable, Any

import time


def emulate_stdin() -> str | bool:
    try:
        with open(file='ex.txt', mode='r', encoding='utf-8') as exfile:
            result: str = exfile.read()
    except OSError as exc:
        print(f'Some OS level problems. ErrN={exc.errno}, error: {exc}')
        return False
    except Exception as exc:
        print(f'Unspecified error: {exc}')
        return False
    else:
        print(f'Successfully read from file with examples.')
        return result


def decorator_time_counter(func: Callable) -> Callable:
    def wrapper_time_counter(*args, **kwargs) -> Any:
        time_start = time.time()
        result = func(*args, **kwargs)
        time_end = time.time()
        time_diff = time_end - time_start
        return result, time_start, time_end, time_diff

    return wrapper_time_counter


@decorator_time_counter
def two_dots_removal_v1(line: str) -> str:
    """
    Scan incoming line for two dots(..) and replace them with 1 symbol before by using loop
    """
    search_result: int = line.find('..')
    while search_result != -1:
        zstart = 0 if search_result == 0 else search_result - 1
        zend: int = search_result + 2
        line = line[:zstart] + line[zend:]
        search_result = line.find('..')
    return line


@decorator_time_counter
def two_dots_removal_v2(line: str) -> str:
    """
     Use addition function to calculate execution time via decorator.
     In case direct usage decorator on recursion - will be many returns with timing. We need one total time execution
    """
    return two_dots_removal_v2_recursion(line=line)


def two_dots_removal_v2_recursion(line: str) -> str:
    """
    Scan incoming line for two dots(..) and replace them with 1 symbol before by using recursion
    """
    if line.find('..') == -1:
        return line
    else:
        search_result: int = line.find('..')
        zstart = 0 if search_result == 0 else search_result - 1
        zend: int = search_result + 2
        new_line = line[:zstart] + line[zend:]
        return_line: str = two_dots_removal_v2_recursion(line=new_line)
        return return_line

# str.replace()
@decorator_time_counter
def one_dot_removal_v1(line: str) -> str:
    """
    Scan incoming line for one dot(.) and remove it by using replace
    """
    new_line: str = line.replace('.', '')
    return new_line

# recursion
@decorator_time_counter
def one_dot_removal_v2(line: str) -> str:
    """
     Use addition function to calculate execution time via decorator.
     In case direct usage decorator on recursion - will be many returns with timing. We need one total time execution
    """
    return one_dot_removal_v2_recursion(line=line)


def one_dot_removal_v2_recursion(line: str) -> str:
    """
    Scan incoming line for one dot(.) and remove it - recursive function
    """
    if line.find('.') == -1:
        return line
    else:
        search_result: int = line.find('.')
        new_line = line[:search_result] + line[search_result + 1:]
        return_line: str = one_dot_removal_v2_recursion(line=new_line)
        return return_line

# while loop
@decorator_time_counter
def one_dot_removal_v3(line: str) -> str:
    """
    Scan incoming line for one dot(.) and remove it by using loop
    """
    search_result: int = line.find('.')
    while search_result != -1:
        line = line[:search_result] + line[search_result + 1:]
        search_result = line.find('.')
    return line

def print_debug(inp_str: str, key: int = 0) -> None:
    if key == 1:
        print(inp_str)


def decrypt(encryption: str) -> str:
    result_data: str = ''
    for line in encryption.split('\n'):
        print_d: str = f'Input text: {line}'
        print_debug(inp_str=print_d, key=DKEY)

        # Check if any number of dots is presented at the string
        if line.find('.') == -1:
            result_data += '[' + line + '] ---> [' + line + ']\n'
            print_d: str = '\tNo dots found for replacement. \n'
            print_debug(inp_str=print_d, key=DKEY)
            continue  # go to next

        # CleanUp cases with two dots <..> - remove dots and symbol before dots
        # use while loop for cleaning
        result_v1: str = two_dots_removal_v1(line)
        print_d: str = ('\tReplace <..> result by using while cycle: "{}" \n'
                        '\tTime Start: {}, Time End: {}. Execution Time: {}\n'.
                        format(result_v1[0], result_v1[1], result_v1[2], result_v1[3]))
        print_debug(inp_str=print_d, key=DKEY)

        # use recursion for cleaning
        result_v2: str = two_dots_removal_v2(line)
        print_d: str = ('\tReplace <..> result by using recursion style: "{}" \n'
                        '\tTime Start: {}, Time End: {}. Execution Time: {}\n'.
                        format(result_v2[0], result_v2[1], result_v2[2], result_v2[3]))
        print_debug(inp_str=print_d, key=DKEY)

        # choose what cleanup methode to use
        result_line: str = result_v1[0][:]

        print_d: str = f'\t---->After two dots replacement: {result_line}\n'
        print_debug(inp_str=print_d, key=DKEY)

        # CleanUp cases with one dot <.> - remove one dot

        # use replace
        result_v1 = one_dot_removal_v1(result_line)
        print_d: str = ('\tReplace <.> result by using str.replace() style: "{}" \n'
                        '\tTime Start: {}, Time End: {}. Execution Time: {}\n'.
                        format(result_v1[0], result_v1[1], result_v1[2], result_v1[3]))
        print_debug(inp_str=print_d, key=DKEY)

        # use recursive function
        result_v2 = one_dot_removal_v2(result_line)
        print_d: str = ('\tReplace <.> result by using recursion style: "{}" \n'
                        '\tTime Start: {}, Time End: {}. Execution Time: {}\n'.
                        format(result_v2[0], result_v2[1], result_v2[2], result_v2[3]))
        print_debug(inp_str=print_d, key=DKEY)

        # use while loop
        result_v3 = one_dot_removal_v3(result_line)
        print_d: str = (('\tReplace <.> result by using while loop style: "{}" \n'
                         '\tTime Start: {}, Time End: {}. Execution Time: {}\n').
                        format(result_v3[0], result_v3[1], result_v3[2], result_v3[3]))

        print_debug(inp_str=print_d, key=DKEY)

        # prepare final output
        result_data += '[' + line + '] ---> [' + result_v1[0] + ']\n'
        print_d: str = f'Finale line for result: {result_v1[0]}'
        print_debug(inp_str=print_d, key=DKEY)

    result_data = str.strip(result_data) + '\n\t * -symbols [ and ] added just for visualization of the strings.'
    return result_data


if __name__ == '__main__':
    DKEY: int = 1  # 0|1 - disable|enable info messages at execution stage

    # True|False - enable|disable data preparing from stdin. False - get from file ex.txt
    get_data_from_stdin: bool = False

    if get_data_from_stdin:
        data: str = sys.stdin.read()
    else:
        data = emulate_stdin()

    decryption: str = decrypt(data.strip())
    print(decryption)
