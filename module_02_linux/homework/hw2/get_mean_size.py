"""
Удобно направлять результат выполнения команды напрямую в программу с помощью конвейера (pipe):

$ ls -l | python3 get_mean_size.py

Напишите функцию get_mean_size, которая на вход принимает результат выполнения команды ls -l,
а возвращает средний размер файла в каталоге.
"""

import sys


def get_mean_size(ls_output: str) -> float:
    total_files: int = 0
    total_size: int = 0
    for line in ls_output.split(sep='\n'):
        if line.startswith('-'):
            try:
                total_size += int(line.split()[4])
                total_files += 1
            except Exception as exc:
                print(f'Some problems. Couldn`t calc file size for line: {line}\n'
                      f'\t\tAssume that the file size hidden here: {line.split()[4]}.\n'
                      f'Error: {exc}')
            else:
                print(f'Line: {line}. \n\t\tFile: {line.split()[8]}. Size: {int(line.split()[4])}')
        else:
            continue
    if total_files == 0 or total_size == 0:
        return 0.0
    else:
        return total_size / total_files

if __name__ == '__main__':
    data: str = sys.stdin.read()
    mean_size: float = get_mean_size(data)
    print(f'Average size is : {mean_size} bytes')
