import subprocess
import sys

def main():
    res = subprocess.run(['python', 'ex1_slave.py'], stdout=sys.stderr)
    print(res)

if __name__ == '__main__':
    main()