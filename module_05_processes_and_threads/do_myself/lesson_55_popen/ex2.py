import subprocess
import shlex
import time
"""
Запустите с помощью объекта Popen команду:
$ sleep 15 && echo "My mission is done here!"
Запустите сразу десять таких объектов так, чтобы всё вместе это заняло примерно 15 секунд, но не более 20.
"""

def main():
    cmd_to_run = ['python', 'test_program.py']
        # 'python test_program.py'
        #"sleep 15 && echo 'My mission is done here!'"
    process_to_run_list = []

    #for i in range(20):
        # proc = subprocess.Popen(cmd_to_run,
        #                         #shell=True,
        #                         stdout=subprocess.PIPE,
        #                         stderr=subprocess.PIPE,
        #                         stdin=subprocess.PIPE
        #                         #text=True
        #                         #executable='/bin/bash'
        #                         )
    for pnum in range(1, 6):
        p = subprocess.Popen(['python', 'test_program.py'],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.PIPE)
        print(f'Process {pnum + 1} started wint PID: {p.pid}. STDOUT = {p.stdout.read()}, STDERR = {p.stderr.read()}')
        process_to_run_list.append(p)

    print(process_to_run_list)
    for proc in process_to_run_list:
        proc.wait()
        print(f'Process with PID {proc.pid} finished with code {proc.returncode}. STDOUT: {proc.stdout.read()}')

def main2():
    cmd_to_run = "sleep 15 && echo 'My mission is done here!'"
    # 'python test_program.py'
    # "sleep 15 && echo 'My mission is done here!'"
    procs = []

    for pnum in range(1,21):
        p = subprocess.Popen(cmd_to_run,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.PIPE
                             , shell=True)
        print(f'Process nimber {pnum} started. PID: {p.pid}')
        procs.append(p)

    for p in procs:
        p.wait()
        if p.returncode == 0:
            print(f'Process {p.pid} finished. STDOUT = {p.stdout.read()}, STDERR = {p.stderr.read()}')



def test_run():
    cmd_to_run = 'sleep 15 && echo "My mission is done here!"'
    print(f'Command to run: {shlex.split(cmd_to_run)}')

    # proc = subprocess.Popen(shlex.split(cmd_to_run), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    proc = subprocess.Popen(cmd_to_run,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE,
                            shell=True)
    print(f'Process started wint PID: {proc.pid}. STDOUT = {proc.stdout.read()}, STDERR = {proc.stderr.read()}')
    proc.wait()
    print(f'Process ended wint PID: {proc.pid}. STDOUT = {proc.stdout.read()}, STDERR = {proc.stderr.read()}')


if __name__ == '__main__':
    dt_start = time.time()
    main2()
    # test_run()
    print(f'Total time: {time.time() - dt_start} sec')
