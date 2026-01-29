"""
Напишите GET-эндпоинт /uptime, который в ответ на запрос будет выводить строку вида f"Current uptime is {UPTIME}",
где UPTIME — uptime системы (показатель того, как долго текущая система не перезагружалась).

Сделать это можно с помощью команды uptime.
"""
import os
import platform
import re
from datetime import datetime
import subprocess, shlex


from flask import Flask

app = Flask(__name__)


def _execute_command(command: str, args: str=None) -> str:
    if args:
        command = f'{command} {args}'
    print(f'Executing command: {command}')
    result = subprocess.run(command, stdout=subprocess.PIPE, text=True)
    print(result.stdout)
    if result.returncode == 0:
        return result.stdout.strip()
    else:
        return ''


def _get_platform() -> str:
    if platform.system() == 'Windows':
        return 'Windows'
    elif platform.system().lower() == 'Linux'.lower() or platform.system().lower() == 'Darwin'.lower():
        return 'Linux'
    else:
        return 'Unknown'

def _get_uptime() -> str:
    """
    Get uptime from windows/linux
    :return: string with boot time
    """
    os_type: str = _get_platform()
    os_type: str = 'Windows'
    if os_type == 'Windows':
        """
        Trying to get boot time from windows systeminfo. Works only for ru locale, 
            update if needed -> get locale -> convert date/time to format YYYY-MM-DD HH:MM:SS according locale
        For test purposes - get info from local file win.txt
        """
        try:
            win_systeminfo_result: str = _execute_command(command='systeminfo', args='/FO LIST')
        except Exception:
            with open('win.txt', mode='r', encoding='utf-8') as f:
                win_systeminfo_result: str = f.read()


        win_boot_string: str = r'(?s)(?<=System Boot Time: ).*?(?=[$\n])'
        win_system_locale_string: str = r'(?s)(?<=System Locale: ).*?(?=[$\n])'
        win_boot_time_pattern = re.compile(win_boot_string)
        win_system_locale_pattern = re.compile(win_system_locale_string)
        win_boot_time: str = win_boot_time_pattern.search(win_systeminfo_result).group()
        win_system_locale: str = win_system_locale_pattern.search(win_systeminfo_result).group()


        if win_system_locale.endswith('Russian'):
            win_boot_date, win_boot_time = win_boot_time.split(',')

            win_boot_date = win_boot_date.strip()
            win_boot_date = win_boot_date[-4:] + '-' + win_boot_date[3:5] + '-' + win_boot_date[:2]
            boot_time_str = f'{win_boot_date} {win_boot_time.strip()}'
            return boot_time_str
        else:
            return 'Can`t get boot time for this windows locale'

    elif os_type == 'Linux':
        """
        Get boot time for linux MAC OS systems. 
            uptime -s -> system boot time
        """

        linux_boot_time_result: str = _execute_command(command='uptime', args=shlex.quote('-s'))
        if linux_boot_time_result:
            return linux_boot_time_result
        else:
            return 'Can`t get boot for this linux platform'
    else:
        return 'Unknown platform'

def calc_uptime() -> str:

    boot_time_str = _get_uptime()

    try:
        boot_date_time = datetime.strptime(boot_time_str, '%Y-%m-%d %H:%M:%S')
        current_time = datetime.now()
        system_uptime: str = str(current_time - boot_date_time)
    except ValueError as e:
        return_str = f'Unconverted data: {e}. \n Returned: {boot_time_str}'
        return return_str
    except Exception as e:
        return_str = f'Error: {e}. \n Returned: {boot_time_str}'
        return return_str
    else:
        return_str = f'Current uptime is: {system_uptime}'
        return return_str




@app.route("/uptime", methods=['GET'])
def uptime() -> str:
    uptime_response: str = calc_uptime()
    return uptime_response


if __name__ == '__main__':
    app.run(debug=True)
