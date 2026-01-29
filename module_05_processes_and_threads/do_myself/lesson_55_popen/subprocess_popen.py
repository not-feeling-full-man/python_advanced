import subprocess
import time


def simple_popen():
    p = subprocess.Popen(['python', 'test_program.py'])
    return p

def simple_popen2():
    p = subprocess.Popen(['python', 'test_program.py'],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.PIPE)
    return p

def simple_popen3():
    dt_start = time.time()
    procs = []

    for pnum in range(1,6):
        p = subprocess.Popen(['python', 'test_program.py'],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.PIPE)
        print(f'Process nimber {pnum} started. PID: {p.pid}')
        procs.append(p)

    for proc in procs:
        proc.wait()
        if b'Done' in proc.stdout.read() and proc.returncode == 0:
            print(f'Process with PID {proc.pid} ended successfully')

    print(f'Total time: {time.time() - dt_start} sec')

def simple_popen4():
    with subprocess.Popen('uptime', stdout=subprocess.PIPE) as proc:
        print(proc.stdout.read())
    print(f'Return code: {proc.returncode}')

if __name__ == '__main__':
    print(__name__)
    #res = simple_popen3()
    # print(res)

    simple_popen3()