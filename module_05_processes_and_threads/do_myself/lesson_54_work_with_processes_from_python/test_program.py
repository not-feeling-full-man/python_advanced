import sys

def main():
    print('Print stdout')
    print('Print stderr', file=sys.stderr)


if __name__ == '__main__':
    main()