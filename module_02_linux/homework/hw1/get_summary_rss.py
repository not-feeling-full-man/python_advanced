"""
С помощью команды ps можно посмотреть список запущенных процессов.
С флагами aux эта команда выведет информацию обо всех процессах, запущенных в системе.

Запустите эту команду и сохраните выданный результат в файл:

$ ps aux > output_file.txt

Столбец RSS показывает информацию о потребляемой памяти в байтах.

Напишите функцию get_summary_rss, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
а возвращает суммарный объём потребляемой памяти в человекочитаемом формате.
Это означает, что ответ надо перевести в байты, килобайты, мегабайты и так далее.
"""
import platform
import os
import re
from pathlib import Path, PurePath

from typing import List

def set_wrk_dir():
    pass

def file_gen() -> bool:
    """
    Check current OS. If not Linux - exit.
        Else: generate file at local folder with "ps aux" command execution result
    :return: True - file created, OS == Linux
        False - shit happens.
    """
    if platform.system() != 'Linux':
        print(f'Can`t proceed: OS not Linux, can`t execute ps aux command.')
        return False

    try:
        result: str = os.popen('ps aux').read()
        with open(file=G_PATH, mode='w', encoding='utf-8') as zfile:
            zfile.write(result)
    except OSError as exc:
        print(f'OS level error occurred. ErrNo {exc.errno}, error:{exc}')
        return False
    except Exception as exc:
        print(f'Unspecified error occurred while file generation. Error: {exc}')
        return False
    else:
        print(f'File {G_PATH} generated. Proceed to the next step.')
        return True


def bytes_converter(value: int, unit_name: str) -> str:
    if value <= 1024:
        out_str: str = str(value) + ' ' + unit_name
        return out_str

    # Find index of the current unit name
    index_un: int = SCALE_LIST.index(unit_name)
    new_value: int = value // 1024

    # if new value > 1024 - run again
    if new_value > 1024 and (index_un + 1) < len(SCALE_LIST):
        result:str = bytes_converter(value=new_value, unit_name=SCALE_LIST[index_un + 1])
        return result

    out_str: str = str(new_value) + ' ' + SCALE_LIST[index_un + 1]
    return out_str


def get_summary_rss(ps_output_file_path: str) -> str | bool:
    """
    Load memory usage data from file. Parse data and calc total.
    :param ps_output_file_path: - file path
    :return:
        str - total mem usage
        bool - False in case smth goes wrong
    """

    try:
        with open(file=ps_output_file_path, mode='r', encoding='utf-8') as zfile:
            zdata: List[str] = zfile.readlines()[1:]

    except OSError as exc:
        print(f'OS level error occurred during file loading. ErrNo {exc.errno}, error:{exc}')
        return False
    except Exception as exc:
        print(f'Unspecified error occurred while file loading. Error: {exc}')
        return False
    else:
        print(f'Data successfully loaded. Proceed to the next step.')

    rss_value: int = 0
    rss_count: int = 0
    for line in zdata:
        try:
            rss_value += int(line.split()[5])
        except ValueError as exc:
            print(f'Can`t convert to int at line {line}. Skip. Proceed to the next line. Error: {exc}')
        except Exception as exc:
            print(f'Unspecified error at line {line}. Skip. Proceed to the next line. Error: {exc}')
        else:
            if int(line.split()[5]) > 0:
                rss_count += 1

    if rss_count == 0:
        print(f'Somthing goes wrong. Nothing to calculate/summarize. Exit')
        return False
    else:
        print(f'Was summarized {rss_count} values.')
        return bytes_converter(value=rss_value, unit_name='Б')



if __name__ == '__main__':

    G_PATH: str = 'report.csv'
    SCALE_LIST: List[str] = ['Б', 'Кб', 'Мб', 'Гб', 'Тб', 'Пб', 'Эб']

    # Generate file with mem usage
    if not file_gen():
        if Path(G_PATH).is_file():
            print(f'Ok, Ok, only for you - will use prepared template.')
        else:
            exit(f'Critical stopper - wrong OS or file with data not created. Exit.')

    # analyze file with mem usage and count total

    summary_rss: str = get_summary_rss(ps_output_file_path=G_PATH)
    if summary_rss == False:
        print(f'Total wasn`t calculated. Exit')
    else:
        print(f'Total RSS memory usage = {summary_rss}')
