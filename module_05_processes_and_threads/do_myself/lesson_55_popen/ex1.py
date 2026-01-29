import subprocess
import shlex
"""
В прошлой практике вы уже несколько раз использовали функцию subprocess.run. 
Попробуйте переписать ваш код по запуску команды ps так, чтобы вместо функции run у вас был объект Popen.
"""

def main():
    cmd_to_run = 'ps -aux'
    with subprocess.Popen(shlex.split(cmd_to_run),
                              stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE,
                              stdin=subprocess.PIPE) as result:
        print(f'Process PID: {result.pid}')
        print(f'Output: {result.stdout.read()}')
        print(f'Return code: {result.returncode}')

    print(f'Process PID: {result.pid}')
    print(f'Return code: {result.returncode}')

if __name__ == '__main__':
    main()