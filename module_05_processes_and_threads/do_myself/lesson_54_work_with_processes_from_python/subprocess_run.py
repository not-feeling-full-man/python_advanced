import subprocess
import time

def run_program():

    res = subprocess.run(['python', 'test_program.py'])
    print(res)

    time.sleep(2)
    res = subprocess.run(['python', 'test_program.py'], capture_output=True)
    print(res)

    time.sleep(2)

    res = subprocess.run(['python', 'test_program.py'], stderr=subprocess.STDOUT)
    print(res)

if __name__ == '__main__':
    run_program()