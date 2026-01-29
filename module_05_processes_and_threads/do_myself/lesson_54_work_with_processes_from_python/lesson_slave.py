import sys


def main():
    print('Print stdout')
    print('Print stderr', file=sys.stderr)
    user_input = input()
    print('User input: "{}"'.format(user_input))


if __name__ == '__main__':
    main()