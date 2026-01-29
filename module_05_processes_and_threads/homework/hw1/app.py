"""
Консольная утилита lsof (List Open Files) выводит информацию о том, какие файлы используют какие-либо процессы.
Эта команда может рассказать много интересного, так как в Unix-подобных системах всё является файлом.

Но нам пока нужна лишь одна из её возможностей.
Запуск lsof -i :port выдаст список процессов, занимающих введённый порт.
Например, lsof -i :5000.

Как мы с вами выяснили, наш сервер отказывается запускаться, если кто-то занял его порт. Напишите функцию,
которая на вход принимает порт и запускает по нему сервер. Если порт будет занят,
она должна найти процесс по этому порту, завершить его и попытаться запустить сервер ещё раз.
"""
import os
import signal
import subprocess
import shlex
import time
import re
from typing import List

from flask import Flask
import pandas as pd


app = Flask(__name__)

class OpenPorts:
    __columns = ['pid', 'command', 'name', 'network', 'port', 'connection_status']
    def __init__(self):
        self.data: pd.DataFrame = pd.DataFrame(columns=self.__columns)
        pd.set_option('display.max_rows', None)
        pd.set_option('display.max_columns', 10)

    def __repr__(self):
        str_out = self.data.to_string()
        return str_out

def start_obstacle_server(port: int = 5000) -> None:
    """
        Start obstacle server in background on specific port
    :return:
    """
    cmd_run_obstacle_server = f'python server.py {str(port)}'

    obstacle_server_start = subprocess.Popen(cmd_run_obstacle_server
                                             , stdout=subprocess.PIPE
                                             , stderr=subprocess.PIPE
                                             , stdin=subprocess.PIPE
                                             , shell=True)
    print(f'Obstacle server started. PID: {obstacle_server_start.pid}')

def parse_data_lsof(lsof_data: str) -> OpenPorts | None:
    """
        Parse plain data from lsof
            extract info:  'pid', 'command', 'name', 'network', 'port', 'connection_status'
    :param lsof_data: incoming plane data from lsof
    :return: DataFrame with info
    """
    find_port = re.compile(r'(?<=:)\d+')
    end_of_record_flag: bool = False
    one_record_dict: dict = {'pid': None,
                             'command': None,
                             'name': None,
                             'network': None,
                             'port': None,
                             'connection_status': None}

    open_ports = OpenPorts()

    for line in lsof_data.split('\n'):

        if line.startswith('p'):
            one_record_dict['pid'] = int(line[1:])
            one_record_dict['command'] = None
            one_record_dict['name'] = None
            one_record_dict['network'] = None
            one_record_dict['port'] = None
            one_record_dict['connection_status'] = None

        elif line.startswith('c'):
            one_record_dict['command'] = line[1:]

        elif line.startswith('n'):
            one_record_dict['name'] = line[1:]
            one_record_dict['network'] = line[1:].split(':')[0]
            one_record_dict['port'] = int(re.search(find_port, line)[0]) # get IP before first :
        elif line.startswith('TST'):
            one_record_dict['connection_status'] = line[4:]
            end_of_record_flag = True
        else:
            continue

        if end_of_record_flag:  # all items are filled
            end_of_record_flag = False

            new_row = pd.DataFrame([one_record_dict])
            open_ports.data = pd.concat([open_ports.data, new_row], ignore_index=True)

    if not open_ports.data.empty:
        return open_ports
    else:
        return None


def get_open_ports() -> OpenPorts | None:
    """
        Get information of used ports in system as plain text. Transform to DataFrame
            Function made for education purposes to play around pandas and dataframes.
            For current task will be enough to return only list of pids for specific port

            Note: lsof parameters
                -i  to select only IP files.
                :nnnn port number
                -P show port numbers instead of service names
                -n do not resolve names
                -F pcnT (prefixes for: PID, Command, name, T - show parameters for network connections)
    :return: None or DataFrame with the table of opened ports
    """

    # prepare command for lsof.
    command_lsof = f'lsof -i -P -n -F pcnT'

    # get list of ports
    lsof_command_execute = subprocess.run(shlex.split(command_lsof)
                                          , capture_output=True
                                          , text=True)
    stdout_text: str = lsof_command_execute.stdout
    stderr_text: str = lsof_command_execute.stderr

    if not stdout_text and not stderr_text:  # no output
        return None
    elif stderr_text:  # error occurred
        print(f'Error occurred for command {command_lsof}')
        return None

    return parse_data_lsof(stdout_text)


def get_pids_by_port(port_to_lookup: int, df_data: OpenPorts) -> List[int] | None:
    """
        Filter data by port number and return list of pids
    :param port_to_lookup: port number to filter
    :param df_data: full scope of open ports
    :return: pid list for specific port
    """

    if not isinstance(port_to_lookup, int):
        print(f'Port must be integer')
        return None

    pids_number_list: List[int] = df_data.data[(df_data.data['port'] == port_to_lookup)
                                & (df_data.data['connection_status'] == 'LISTEN')]['pid'].tolist()
    if pids_number_list:
        print(df_data)
        return pids_number_list
    else:
        return None


def kill_processes_by_pid(pid_list: List[int]) -> None:
    """
        Kill all processes by list of pids
    """
    for pid in pid_list:
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            print(f'Process with pid {pid} not found')
            continue
        else:
            print(f'Process with pid {pid} killed')

@app.route('/')
def index():
    return 'This is a new server at the same port!'

def run(port: int) -> None:
    """
    Запускает flask-приложение по переданному порту.
    @param port: порт
    """

    app.run(port=port, debug=True)

def main():
    """
        Main program flow with the following steps:
            1. Start obstacle server
            2. Get list of all opened ports
            3. Get list of pids for specific port
            4. Kill processes by pids
            5. Start Flask server on port 5000

    """
    # desired port to work with
    working_port: int = 5000

    # 1. Start obstacle server on port 5000
    start_obstacle_server(port=working_port)

    # wait obstacle server to start
    time.sleep(2)


    # 2. Get list of all opened ports
    open_ports_table: OpenPorts = get_open_ports()
    if not open_ports_table:
        print(f'No opened ports! Is computer still alive?')

    # 3. Get list of pids for specified port
    list_of_pids: List[int] = get_pids_by_port(port_to_lookup=working_port, df_data=open_ports_table)
    print(f'List of pids: {list_of_pids}')

    # 4. Kill processes by pids
    kill_processes_by_pid(pid_list=list_of_pids)
    print(get_open_ports())

    # 5. Start new Flask server on port 5000
    run(port=working_port)

if __name__ == '__main__':
    main()

