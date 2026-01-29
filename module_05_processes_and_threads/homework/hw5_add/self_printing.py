"""
Напишите код, который выводит сам себя.
Обратите внимание, что скрипт может быть расположен в любом месте.
"""

result = 0
for n in range(1, 11):
    result += n ** 2

# Secret magic code
import sys

with open(sys.argv[0]) as file:
    print(file.read())
