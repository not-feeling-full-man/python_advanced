import sys

def main():
    print('StdOut normal')
    print('StdError output', file=sys.stderr)


if __name__ == '__main__':
    main()