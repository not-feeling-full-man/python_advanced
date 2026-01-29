"""
Задача 3. JSON-логирование
Что нужно сделать
Удобно сохранять логи в определённом формате, чтобы затем их можно было фильтровать и анализировать. Сконфигурируйте логгер так, чтобы он писал логи в файл skillbox_json_messages.log в следующем формате:

{"time": "<время>", "level": "<уровень лога>", "message": "<сообщение>"}
Но есть проблема: если в message передать двойную кавычку, то лог перестанет быть валидной JSON-строкой:

{"time": "21:54:15", "level": "INFO", "message": "" "}
Чтобы этого избежать, потребуется LoggerAdapter. Это класс из модуля logging, который позволяет модифицировать логи перед тем, как они выводятся.

У него есть единственный метод — process, который изменяет сообщение или именованные аргументы, переданные на вход.

class JsonAdapter(logging.LoggerAdapter):
def process(self, msg, kwargs):
# меняем msg
return msg, kwargs
Использовать можно так:

logger = JsonAdapter(logging.getLogger(__name__))
logger.info('Сообщение')
Вам нужно дописать метод process так, чтобы в логах была всегда JSON-валидная строка.

Советы и рекомендации
LoggerAdapter Objects.
Обратите внимание: кавычки нужно экранировать, а не удалять или заменять на другие. Помимо кавычек есть и другие тонкости, например переносы строк. Чтобы всё учесть, воспользуйтесь методом json.dumps.


Что оценивается
Лог выводится в формате JSON.
Лог является валидной JSON-строкой.
"""

from logger import logger
import json

def main():
    logger.info('Message')
    logger.error('quotation mark)"')
    logger.debug("Another message")


    logger.info(f'Test message 1')
    logger.warning(f'Test message 2')
    logger.error(f'Test message 3')
    logger.debug(f'Test message 4')

    logger.info(f'Test message 1 with quotes "')
    logger.info(f'Test message 2 with quotes ""')
    logger.info(f"Test message 3 with quotes """)
    zdict_double = {"a":"aaa", "b":"bbb", "c":"ccc"}
    zdict_single = {'a': 'aaa', 'b': 'bbb', 'c': 'ccc'}
    zlist_single = ['a', 'b', 'c']
    zlist_double = ["a", "b", "c",]

    logger.info(f'Dictionary single: {zdict_single}')
    logger.info(f'Dictionary double: {zdict_double}')
    logger.info(f'List single: {zlist_single}')
    logger.info(f'List double: {zlist_double}')

def read_json_file():
    with open('skillbox_json_messages.log', 'r') as f:
        for line in f:
            try:
                json.loads(line)
                print(f'JSON: {line}', sep='', end='')
            except json.JSONDecodeError as e:
                print(f'JSONDecodeError: {line}, Error: {e}')



if __name__ == '__main__':
    logger.info(f'Start {__name__}')
    main()
    logger.info(f'Finish {__name__}')

    # Just for testing purposes - read json lines from file
    read_json_file()


