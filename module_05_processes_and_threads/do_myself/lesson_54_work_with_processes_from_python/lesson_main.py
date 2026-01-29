import subprocess

def run_program():

    res = subprocess.run(['python', 'lesson_slave.py'], input=b'some input\nother input')
    print(res)

if __name__ == '__main__':
    run_program()